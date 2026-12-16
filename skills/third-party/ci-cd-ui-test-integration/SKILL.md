---
name: ci-cd-ui-test-integration
description: Complete CI/CD integration guide for UI testing — GitHub Actions, GitLab CI, Jenkins, Bitrise, Azure DevOps. Covers parallelization, artifact collection, flakiness management, test sharding, and deployment gates.
author: research-based
version: 1.0.0
tags:
  - ci-cd
  - github-actions
  - gitlab-ci
  - jenkins
  - bitrise
  - azure-devops
  - parallelization
  - test-sharding
  - flakiness
  - deployment-gates
---

# CI/CD Integration for UI Tests

UI tests are slow, flaky, and resource-intensive. This skill provides battle-tested patterns for integrating UI tests into CI/CD pipelines across all major platforms, with focus on speed, reliability, and actionable feedback.

---

## Core Principles

1. **Fail Fast** — Run smoke tests first, full suite only on merge
2. **Parallelize Everything** — Shard by test file, device, browser
3. **Collect Artifacts** — Videos, screenshots, traces, logs, HAR files
4. **Quarantine Flaky Tests** — Don't let them block; track and fix separately
5. **Gate Deployments** — Require green UI tests for production
6. **Test on Real Devices** — Emulators for speed, real devices for release

---

## GitHub Actions — Complete Setup

### Workflow Structure
```yaml
# .github/workflows/ui-tests.yml
name: UI Tests
on:
  push:
    branches: [main, develop]
  pull_request:
    branches: [main]
  workflow_dispatch:
    inputs:
      test-suite:
        description: 'Test suite to run'
        required: true
        default: 'smoke'
        type: choice
        options: [smoke, regression, visual, a11y, full]

env:
  # Shared configuration
  BASE_URL: https://staging.example.com
  PLAYWRIGHT_WORKERS: 4
  PERCY_TOKEN: ${{ secrets.PERCY_TOKEN }}
  BROWSERSTACK_USERNAME: ${{ secrets.BROWSERSTACK_USERNAME }}
  BROWSERSTACK_ACCESS_KEY: ${{ secrets.BROWSERSTACK_ACCESS_KEY }}

jobs:
  # ┌─────────────────────────────────────────────────────────────┐
  # │ SMOKE TESTS — Every PR, < 5 min                            │
  # └─────────────────────────────────────────────────────────────┘
  smoke-web:
    name: Smoke — Web (Chromium)
    if: github.event.inputs.test-suite == 'smoke' || github.event_name != 'workflow_dispatch'
    runs-on: ubuntu-latest
    timeout-minutes: 10
    steps:
      - uses: actions/checkout@v4
      - uses: actions/setup-node@v4
        with: { node-version: '20', cache: 'npm' }
      - run: npm ci
      - run: npx playwright install --with-deps chromium
      - name: Run Smoke Tests
        run: npx playwright test --project=chromium --grep @smoke
      - name: Upload Artifacts
        if: always()
        uses: actions/upload-artifact@v4
        with:
          name: smoke-web-results
          path: |
            test-results/
            playwright-report/
          retention-days: 7

  smoke-ios:
    name: Smoke — iOS (Simulator)
    runs-on: macos-latest
    timeout-minutes: 15
    steps:
      - uses: actions/checkout@v4
      - uses: maxim-lobanov/setup-xcode@v1
        with: { xcode-version: '16.0' }
      - name: Run Smoke Tests
        run: xcodebuild test -scheme MyAppUITests -destination 'platform=iOS Simulator,name=iPhone 15,OS=18.0' -only-testing:MyAppUITests/SmokeTests
      - name: Upload Artifacts
        if: always()
        uses: actions/upload-artifact@v4
        with:
          name: smoke-ios-results
          path: |
            **/Logs/Test/*.xcresult
          retention-days: 7

  smoke-android:
    name: Smoke — Android (Emulator)
    runs-on: ubuntu-latest
    timeout-minutes: 15
    steps:
      - uses: actions/checkout@v4
      - uses: actions/setup-java@v4
        with: { distribution: 'temurin', java-version: '17' }
      - uses: reactivecircus/android-emulator-runner@v2
        with:
          api-level: 34
          force-avd-creation: false
          emulator-options: -no-window -no-audio -no-boot-anim
      - name: Run Smoke Tests
        run: ./gradlew connectedDebugAndroidTest -Pandroid.testInstrumentationRunnerArguments.class=com.example.SmokeTestSuite
      - name: Upload Artifacts
        if: always()
        uses: actions/upload-artifact@v4
        with:
          name: smoke-android-results
          path: |
            **/build/reports/androidTests/connected/**
          retention-days: 7

  # ┌─────────────────────────────────────────────────────────────┐
  # │ REGRESSION — Merge to main, < 30 min                       │
  # └─────────────────────────────────────────────────────────────┘
  regression-web:
    name: Regression — Web (Multi-browser)
    if: github.ref == 'refs/heads/main' || github.event.inputs.test-suite == 'regression'
    needs: [smoke-web, smoke-ios, smoke-android]
    runs-on: ubuntu-latest
    timeout-minutes: 30
    strategy:
      fail-fast: false
      matrix:
        project: [chromium, firefox, webkit]
    steps:
      - uses: actions/checkout@v4
      - uses: actions/setup-node@v4
        with: { node-version: '20', cache: 'npm' }
      - run: npm ci
      - run: npx playwright install --with-deps ${{ matrix.project }}
      - name: Run Regression Tests
        run: npx playwright test --project=${{ matrix.project }} --grep @regression
      - name: Upload Artifacts
        if: always()
        uses: actions/upload-artifact@v4
        with:
          name: regression-web-${{ matrix.project }}
          path: |
            test-results/
            playwright-report/
          retention-days: 14

  regression-ios:
    name: Regression — iOS (Real Device via BrowserStack)
    if: github.ref == 'refs/heads/main' && env.BROWSERSTACK_USERNAME
    needs: [smoke-web, smoke-ios, smoke-android]
    runs-on: macos-latest
    timeout-minutes: 45
    steps:
      - uses: actions/checkout@v4
      - uses: maxim-lobanov/setup-xcode@v1
        with: { xcode-version: '16.0' }
      - name: Build for BrowserStack
        run: xcodebuild build-for-testing -scheme MyAppUITests -destination 'generic/platform=iOS' -derivedDataPath ./build
      - name: Upload to BrowserStack
        run: |
          curl -u "$BROWSERSTACK_USERNAME:$BROWSERSTACK_ACCESS_KEY" \
            -X POST "https://api-cloud.browserstack.com/app-automate/xcuitest/v2/build" \
            -F "file=@./build/Build/Products/Debug-iphoneos/MyAppUITests-Runner.app" \
            -F 'devices=["iPhone 15-18.0", "iPhone 15 Pro-18.0", "iPad Pro 12.9-18.0"]'
      - name: Wait for Results
        run: |
          # Poll BrowserStack API for completion
          # (Use browserstack-sdk or custom script)

  regression-android:
    name: Regression — Android (Real Devices via BrowserStack)
    if: github.ref == 'refs/heads/main' && env.BROWSERSTACK_USERNAME
    needs: [smoke-web, smoke-ios, smoke-android]
    runs-on: ubuntu-latest
    timeout-minutes: 45
    steps:
      - uses: actions/checkout@v4
      - uses: actions/setup-java@v4
        with: { distribution: 'temurin', java-version: '17' }
      - name: Build & Upload
        run: ./gradlew assembleDebug assembleAndroidTest browserstackUpload
      - name: Run on BrowserStack
        run: browserstack-sdk test --config browserstack.yml
        env:
          BROWSERSTACK_USERNAME: ${{ secrets.BROWSERSTACK_USERNAME }}
          BROWSERSTACK_ACCESS_KEY: ${{ secrets.BROWSERSTACK_ACCESS_KEY }}

  # ┌─────────────────────────────────────────────────────────────┐
  # │ VISUAL REGRESSION — All platforms                          │
  # └─────────────────────────────────────────────────────────────┘
  visual-web:
    name: Visual — Web (Percy)
    if: github.ref == 'refs/heads/main' || github.event.inputs.test-suite == 'visual'
    needs: [smoke-web]
    runs-on: ubuntu-latest
    timeout-minutes: 20
    steps:
      - uses: actions/checkout@v4
      - uses: actions/setup-node@v4
        with: { node-version: '20', cache: 'npm' }
      - run: npm ci
      - run: npx playwright install --with-deps chromium
      - name: Run Visual Tests
        run: npx percy exec -- npx playwright test --project=chromium --grep @visual
        env:
          PERCY_TOKEN: ${{ secrets.PERCY_TOKEN }}
          PERCY_GITHUB_TOKEN: ${{ secrets.GITHUB_TOKEN }}

  visual-ios:
    name: Visual — iOS (Percy)
    if: github.ref == 'refs/heads/main' && env.BROWSERSTACK_USERNAME
    needs: [smoke-ios]
    runs-on: macos-latest
    timeout-minutes: 30
    steps:
      - uses: actions/checkout@v4
      - uses: maxim-lobanov/setup-xcode@v1
        with: { xcode-version: '16.0' }
      - name: Run Visual Tests on BrowserStack
        run: |
          # Use BrowserStack Percy SDK for iOS
          # percy exec -- xcodebuild test ...

  visual-android:
    name: Visual — Android (Percy)
    if: github.ref == 'refs/heads/main' && env.BROWSERSTACK_USERNAME
    needs: [smoke-android]
    runs-on: ubuntu-latest
    timeout-minutes: 30
    steps:
      - uses: actions/checkout@v4
      - uses: actions/setup-java@v4
        with: { distribution: 'temurin', java-version: '17' }
      - name: Run Visual Tests on BrowserStack
        run: |
          # Use BrowserStack Percy SDK for Android
          # percy exec -- ./gradlew connectedDebugAndroidTest ...

  # ┌─────────────────────────────────────────────────────────────┐
  # │ ACCESSIBILITY — All platforms                              │
  # └─────────────────────────────────────────────────────────────┘
  a11y-web:
    name: Accessibility — Web (axe)
    if: github.ref == 'refs/heads/main' || github.event.inputs.test-suite == 'a11y'
    needs: [smoke-web]
    runs-on: ubuntu-latest
    timeout-minutes: 15
    steps:
      - uses: actions/checkout@v4
      - uses: actions/setup-node@v4
        with: { node-version: '20', cache: 'npm' }
      - run: npm ci
      - run: npx playwright install --with-deps chromium
      - name: Run A11y Tests
        run: npx playwright test --project=chromium --grep @a11y

  # ┌─────────────────────────────────────────────────────────────┐
  # │ DEPLOYMENT GATE — Block deploy on UI test failure         │
  # └─────────────────────────────────────────────────────────────┘
  deployment-gate:
    name: Deployment Gate
    if: github.ref == 'refs/heads/main'
    needs: 
      - regression-web
      - regression-ios
      - regression-android
      - visual-web
      - visual-ios
      - visual-android
      - a11y-web
    runs-on: ubuntu-latest
    steps:
      - name: Check All UI Tests Passed
        run: |
          echo "✅ All UI test suites passed"
          echo "🚀 Safe to deploy to production"
      # Add deployment step here (e.g., trigger CD pipeline)
```

### Reusable Workflows (DRY)
```yaml
# .github/workflows/reusable-playwright.yml
name: Reusable Playwright Tests
on:
  workflow_call:
    inputs:
      project:
        required: true
        type: string
      grep:
        required: false
        type: string
        default: ''
      workers:
        required: false
        type: number
        default: 4
    secrets:
      PERCY_TOKEN:
        required: false
      BROWSERSTACK_USERNAME:
        required: false
      BROWSERSTACK_ACCESS_KEY:
        required: false

jobs:
  test:
    runs-on: ubuntu-latest
    timeout-minutes: 30
    steps:
      - uses: actions/checkout@v4
      - uses: actions/setup-node@v4
        with: { node-version: '20', cache: 'npm' }
      - run: npm ci
      - run: npx playwright install --with-deps ${{ inputs.project }}
      - name: Run Tests
        run: npx playwright test --project=${{ inputs.project }} ${{ inputs.grep }} --workers=${{ inputs.workers }}
      - name: Upload Artifacts
        if: always()
        uses: actions/upload-artifact@v4
        with:
          name: playwright-${{ inputs.project }}-results
          path: |
            test-results/
            playwright-report/
          retention-days: 14
```

---

## GitLab CI — Complete Setup

```yaml
# .gitlab-ci.yml
stages:
  - smoke
  - regression
  - visual
  - a11y
  - deploy

variables:
  NODE_VERSION: "20"
  PLAYWRIGHT_BROWSERS_PATH: "${CI_PROJECT_DIR}/.playwright-browsers"
  # Cache browsers
  cache:
    key: "${CI_JOB_NAME}-${CI_COMMIT_REF_SLUG}"
    paths:
      - .playwright-browsers/
      - node_modules/

# ┌─────────────────────────────────────────────────────────────┐
# SMOKE — Every pipeline
# └─────────────────────────────────────────────────────────────┘
smoke-web:
  stage: smoke
  image: mcr.microsoft.com/playwright:v1.45-noble
  script:
    - npm ci
    - npx playwright test --project=chromium --grep @smoke
  artifacts:
    when: always
    expire_in: 1 week
    paths:
      - test-results/
      - playwright-report/
  rules:
    - if: $CI_PIPELINE_SOURCE == "merge_request_event"
    - if: $CI_COMMIT_BRANCH == "main"

smoke-android:
  stage: smoke
  image: openjdk:17
  before_script:
    - apt-get update && apt-get install -y --no-install-recommends unzip
    - wget -q https://dl.google.com/android/repository/commandlinetools-linux-11076708_latest.zip
    - unzip -q commandlinetools-linux-11076708_latest.zip -d /opt/android
    - export ANDROID_HOME=/opt/android
    - export PATH=$PATH:$ANDROID_HOME/cmdline-tools/latest/bin:$ANDROID_HOME/platform-tools
    - yes | sdkmanager --licenses
    - sdkmanager "platform-tools" "platforms;android-34" "emulator" "system-images;android-34;default;arm64"
    - avdmanager create avd -n test -k "system-images;android-34;default;arm64" --force
    - $ANDROID_HOME/emulator/emulator -avd test -no-window -no-audio -no-boot-anim &
    - ./gradlew assembleDebug assembleAndroidTest
  script:
    - ./gradlew connectedDebugAndroidTest -Pandroid.testInstrumentationRunnerArguments.class=com.example.SmokeTestSuite
  artifacts:
    when: always
    expire_in: 1 week
    paths:
      - **/build/reports/androidTests/connected/
  rules:
    - if: $CI_PIPELINE_SOURCE == "merge_request_event"
    - if: $CI_COMMIT_BRANCH == "main"

# ┌─────────────────────────────────────────────────────────────┐
# REGRESSION — Main branch only
# └─────────────────────────────────────────────────────────────┘
regression-web:
  stage: regression
  image: mcr.microsoft.com/playwright:v1.45-noble
  parallel:
    matrix:
      - PROJECT: [chromium, firefox, webkit]
  script:
    - npm ci
    - npx playwright test --project=$PROJECT --grep @regression
  artifacts:
    when: always
    expire_in: 2 weeks
    paths:
      - test-results/
      - playwright-report/
  rules:
    - if: $CI_COMMIT_BRANCH == "main"

# ┌─────────────────────────────────────────────────────────────┐
# VISUAL — Percy integration
# └─────────────────────────────────────────────────────────────┘
visual-web:
  stage: visual
  image: mcr.microsoft.com/playwright:v1.45-noble
  script:
    - npm ci
    - npx percy exec -- npx playwright test --project=chromium --grep @visual
  variables:
    PERCY_TOKEN: $PERCY_TOKEN
    PERCY_GITLAB_TOKEN: $CI_JOB_TOKEN
  rules:
    - if: $CI_COMMIT_BRANCH == "main"

# ┌─────────────────────────────────────────────────────────────┐
# DEPLOYMENT GATE
# └─────────────────────────────────────────────────────────────┘
deploy_gate:
  stage: deploy
  script:
    - echo "All UI tests passed. Triggering deployment..."
    - curl -X POST $DEPLOY_WEBHOOK_URL
  rules:
    - if: $CI_COMMIT_BRANCH == "main"
  needs:
    - regression-web
    - visual-web
    - smoke-android
    # Add iOS job if using macOS runners
```

---

## Jenkins — Declarative Pipeline

```groovy
// Jenkinsfile
pipeline {
    agent none
    
    environment {
        NODE_VERSION = '20'
        PERCY_TOKEN = credentials('percy-token')
        BROWSERSTACK_USERNAME = credentials('browserstack-username')
        BROWSERSTACK_ACCESS_KEY = credentials('browserstack-access-key')
    }
    
    stages {
        stage('Smoke Tests') {
            parallel {
                stage('Web Smoke') {
                    agent { label 'ubuntu-playwright' }
                    steps {
                        sh 'npm ci'
                        sh 'npx playwright install --with-deps chromium'
                        sh 'npx playwright test --project=chromium --grep @smoke'
                    }
                    post {
                        always {
                            archiveArtifacts artifacts: 'test-results/**, playwright-report/**', fingerprint: true
                        }
                    }
                }
                
                stage('Android Smoke') {
                    agent { label 'ubuntu-android' }
                    steps {
                        sh './gradlew assembleDebug assembleAndroidTest'
                        sh './gradlew connectedDebugAndroidTest -Pandroid.testInstrumentationRunnerArguments.class=com.example.SmokeTestSuite'
                    }
                    post {
                        always {
                            archiveArtifacts artifacts: '**/build/reports/androidTests/connected/**', fingerprint: true
                        }
                    }
                }
                
                stage('iOS Smoke') {
                    agent { label 'macos-xcode' }
                    steps {
                        sh 'xcodebuild test -scheme MyAppUITests -destination "platform=iOS Simulator,name=iPhone 15,OS=18.0" -only-testing:MyAppUITests/SmokeTests'
                    }
                    post {
                        always {
                            archiveArtifacts artifacts: '**/Logs/Test/*.xcresult', fingerprint: true
                        }
                    }
                }
            }
        }
        
        stage('Regression Tests') {
            when { branch 'main' }
            parallel {
                stage('Web Regression') {
                    agent { label 'ubuntu-playwright' }
                    matrix {
                        axes {
                            axis {
                                name 'BROWSER'
                                values 'chromium', 'firefox', 'webkit'
                            }
                        }
                    }
                    steps {
                        sh 'npm ci'
                        sh 'npx playwright install --with-deps ${BROWSER}'
                        sh 'npx playwright test --project=${BROWSER} --grep @regression'
                    }
                    post {
                        always {
                            archiveArtifacts artifacts: 'test-results/**, playwright-report/**', fingerprint: true
                        }
                    }
                }
                
                stage('Mobile Regression (BrowserStack)') {
                    agent { label 'ubuntu-browserstack' }
                    when { expression { env.BROWSERSTACK_USERNAME != '' } }
                    steps {
                        sh './gradlew browserstackUpload'
                        sh 'browserstack-sdk test --config browserstack.yml'
                    }
                }
            }
        }
        
        stage('Visual Regression') {
            when { branch 'main' }
            parallel {
                stage('Web Visual (Percy)') {
                    agent { label 'ubuntu-playwright' }
                    steps {
                        sh 'npm ci'
                        sh 'npx percy exec -- npx playwright test --project=chromium --grep @visual'
                    }
                }
            }
        }
        
        stage('Accessibility') {
            when { branch 'main' }
            steps {
                sh 'npx playwright test --project=chromium --grep @a11y'
            }
        }
        
        stage('Deploy Gate') {
            when { branch 'main' }
            steps {
                script {
                    // Check all previous stages passed
                    currentBuild.result = 'SUCCESS'
                    echo "✅ All UI tests passed. Safe to deploy."
                    // sh 'curl -X POST $DEPLOY_WEBHOOK'
                }
            }
        }
    }
    
    post {
        always {
            cleanWs()
        }
        failure {
            emailext (
                subject: "UI Tests Failed: ${env.JOB_NAME} #${env.BUILD_NUMBER}",
                body: """Build failed. Check console: ${env.BUILD_URL}
                Test reports: ${env.BUILD_URL}artifact/test-results/""",
                to: '${DEFAULT_RECIPIENTS}'
            )
        }
    }
}
```

---

## Bitrise — Mobile-First CI

```yaml
# bitrise.yml
format_version: '11'
default_step_lib_source: https://github.com/bitrise-io/bitrise-steplib.git

workflows:
  primary:
    steps:
      - activate-ssh-key@4:
          run_if: '{{getenv "SSH_RSA_PRIVATE_KEY" | ne ""}}'
      - git-clone@6: {}
      - cache-pull@2: {}
      
      # Android
      - android-build@1:
          inputs:
            - module: app
            - variant: debug
            - gradlew_path: "./gradlew"
      
      - virtual-device-testing-for-android@1:
          inputs:
            - test_apk_path: "$BITRISE_APK_PATH"
            - test_runner_apk_path: "$BITRISE_TEST_APK_PATH"
            - device_specs: '["model=Pixel 8,version=34,locale=en,orientation=portrait"]'
            - gcloud_service_account_json: "$GCLOUD_SERVICE_ACCOUNT_JSON"
      
      # iOS
      - certificate-and-profile-installer@2: {}
      - xcode-test@4:
          inputs:
            - scheme: MyAppUITests
            - device: 'iPhone 15'
            - os_version: '18.0'
            - test_plan: 'SmokeTests'
      
      - deploy-to-bitrise-io@2: {}

    envs:
      - opts:
          is_expand: false
        GRADLEW_PATH: "./gradlew"

  regression:
    steps:
      - activate-ssh-key@4: {}
      - git-clone@6: {}
      - cache-pull@2: {}
      
      - android-build@1:
          inputs:
            - module: app
            - variant: debugAndroidTest
      
      - virtual-device-testing-for-android@1:
          inputs:
            - test_apk_path: "$BITRISE_APK_PATH"
            - test_runner_apk_path: "$BITRISE_TEST_APK_PATH"
            - device_specs: |
                [
                  {"model": "Pixel 8", "version": "34"},
                  {"model": "Pixel 7", "version": "33"},
                  {"model": "Galaxy S24", "version": "34"},
                  {"model": "Pixel Fold", "version": "34"}
                ]
      
      - xcode-test@4:
          inputs:
            - scheme: MyAppUITests
            - devices: |
                [
                  {"name": "iPhone 15", "os": "18.0"},
                  {"name": "iPhone 15 Pro Max", "os": "18.0"},
                  {"name": "iPad Pro 12.9", "os": "18.0"}
                ]
            - test_plan: 'RegressionTests'
      
      - deploy-to-bitrise-io@2: {}
```

---

## Azure DevOps — YAML Pipelines

```yaml
# azure-pipelines.yml
trigger:
  - main
  - develop

pr:
  - main

variables:
  NODE_VERSION: '20'
  PERCY_TOKEN: $(PERCY_TOKEN)

stages:
- stage: Smoke
  displayName: Smoke Tests
  jobs:
  - job: WebSmoke
    displayName: Web Smoke (Chromium)
    pool:
      vmImage: 'ubuntu-latest'
    steps:
    - task: NodeTool@0
      inputs: { versionSpec: '20' }
    - script: npm ci
    - script: npx playwright install --with-deps chromium
    - script: npx playwright test --project=chromium --grep @smoke
    - publish: test-results
      artifact: web-smoke-results
      condition: always()

  - job: AndroidSmoke
    displayName: Android Smoke
    pool:
      vmImage: 'ubuntu-latest'
    steps:
    - task: Gradle@3
      inputs:
        gradleWrapperFile: 'gradlew'
        tasks: 'assembleDebug assembleAndroidTest connectedDebugAndroidTest'
        options: '-Pandroid.testInstrumentationRunnerArguments.class=com.example.SmokeTestSuite'
    - publish: '**/build/reports/androidTests/connected/**'
      artifact: android-smoke-results
      condition: always()

- stage: Regression
  displayName: Regression Tests
  dependsOn: Smoke
  condition: and(succeeded(), eq(variables['Build.SourceBranch'], 'refs/heads/main'))
  jobs:
  - job: WebRegression
    displayName: Web Regression (Multi-browser)
    pool:
      vmImage: 'ubuntu-latest'
    strategy:
      matrix:
        chromium:
          BROWSER: 'chromium'
        firefox:
          BROWSER: 'firefox'
        webkit:
          BROWSER: 'webkit'
    steps:
    - task: NodeTool@0
      inputs: { versionSpec: '20' }
    - script: npm ci
    - script: npx playwright install --with-deps $(BROWSER)
    - script: npx playwright test --project=$(BROWSER) --grep @regression
    - publish: test-results
      artifact: web-regression-$(BROWSER)-results
      condition: always()

  - job: MobileRegression
    displayName: Mobile Regression (BrowserStack)
    pool:
      vmImage: 'ubuntu-latest'
    steps:
    - task: Gradle@3
      inputs:
        gradleWrapperFile: 'gradlew'
        tasks: 'browserstackUpload'
    - script: browserstack-sdk test --config browserstack.yml
      env:
        BROWSERSTACK_USERNAME: $(BROWSERSTACK_USERNAME)
        BROWSERSTACK_ACCESS_KEY: $(BROWSERSTACK_ACCESS_KEY)

- stage: Visual
  displayName: Visual Regression
  dependsOn: Regression
  condition: and(succeeded(), eq(variables['Build.SourceBranch'], 'refs/heads/main'))
  jobs:
  - job: WebVisual
    displayName: Web Visual (Percy)
    pool:
      vmImage: 'ubuntu-latest'
    steps:
    - task: NodeTool@0
      inputs: { versionSpec: '20' }
    - script: npm ci
    - script: npx percy exec -- npx playwright test --project=chromium --grep @visual
      env:
        PERCY_TOKEN: $(PERCY_TOKEN)

- stage: DeployGate
  displayName: Deployment Gate
  dependsOn: Visual
  condition: and(succeeded(), eq(variables['Build.SourceBranch'], 'refs/heads/main'))
  jobs:
  - job: Gate
    displayName: Deployment Gate
    pool:
      vmImage: 'ubuntu-latest'
    steps:
    - script: echo "All UI tests passed. Triggering deployment..."
```

---

## Parallelization & Sharding Strategies

### Playwright Sharding
```yaml
# GitHub Actions - shard across multiple runners
jobs:
  playwright-sharded:
    runs-on: ubuntu-latest
    strategy:
      fail-fast: false
      matrix:
        shard: [1, 2, 3, 4]
    steps:
      - uses: actions/checkout@v4
      - uses: actions/setup-node@v4
        with: { node-version: '20', cache: 'npm' }
      - run: npm ci
      - run: npx playwright install --with-deps chromium
      - name: Run Shard
        run: npx playwright test --shard=${{ matrix.shard }}/4
      - name: Upload Results
        if: always()
        uses: actions/upload-artifact@v4
        with:
          name: playwright-shard-${{ matrix.shard }}
          path: test-results/
```

### Android Test Sharding
```gradle
// build.gradle.kts
android {
    testOptions {
        execution 'ANDROIDX_TEST_ORCHESTRATOR'
        // Or use Gradle Managed Devices for parallel
        managedDevices {
            devices {
                create("pixel8_api34_1", ManagedVirtualDevice::class) { device = "pixel_8"; apiLevel = 34 }
                create("pixel8_api34_2", ManagedVirtualDevice::class) { device = "pixel_8"; apiLevel = 34 }
                create("pixel8_api34_3", ManagedVirtualDevice::class) { device = "pixel_8"; apiLevel = 34 }
                create("pixel8_api34_4", ManagedVirtualDevice::class) { device = "pixel_8"; apiLevel = 34 }
            }
        }
    }
}
```
```bash
# Run in parallel
./gradlew pixel8Api34_1DebugAndroidTest pixel8Api34_2DebugAndroidTest pixel8Api34_3DebugAndroidTest pixel8Api34_4DebugAndroidTest --parallel
```

### Test Splitting by Timing (Knapsack Pro)
```yaml
# GitHub Actions with knapsack_pro for optimal splitting
jobs:
  rspec:
    runs-on: ubuntu-latest
    strategy:
      matrix:
        ci_node_index: [0, 1, 2, 3]
        ci_node_total: [4]
    steps:
      - uses: actions/checkout@v4
      - run: bundle install
      - name: Run tests with knapsack_pro
        run: |
          bundle exec knapsack_pro rspec --ci-node-index=${{ matrix.ci_node_index }} --ci-node-total=${{ matrix.ci_node_total }}
```

---

## Flakiness Management

### 1. Quarantine Flaky Tests
```typescript
// playwright.config.ts
export default defineConfig({
  // Mark flaky tests
  testDir: './tests',
  
  // Retry only on CI
  retries: process.env.CI ? 2 : 0,
  
  // Separate flaky test file
  // tests/flaky/ - run separately, don't block
});

// In test file
test.describe('Flaky Tests (Quarantined)', () => {
  test.flaky('occasionally fails', async ({ page }) => {
    // This test is known flaky, tracked in issue #123
  });
});
```

### 2. Flakiness Dashboard
```yaml
# .github/workflows/flakiness-report.yml
name: Flakiness Report
on:
  schedule:
    - cron: '0 6 * * MON'  # Weekly
  workflow_dispatch:

jobs:
  analyze:
    runs-on: ubuntu-latest
    steps:
      - uses: actions/checkout@v4
      - uses: actions/download-artifact@v4
        with:
          pattern: *-results
          path: artifacts/
      - name: Analyze Flakiness
        run: |
          # Parse test results, calculate flakiness rate
          # Post to dashboard / create issue if > 1%
```

### 3. Automatic Retry with Backoff
```typescript
// Custom retry helper
async function retryWithBackoff<T>(
  fn: () => Promise<T>,
  maxRetries = 3,
  baseDelay = 1000
): Promise<T> {
  for (let i = 0; i <= maxRetries; i++) {
    try {
      return await fn();
    } catch (error) {
      if (i === maxRetries) throw error;
      const delay = baseDelay * Math.pow(2, i) + Math.random() * 1000;
      await new Promise(r => setTimeout(r, delay));
    }
  }
  throw new Error('Unreachable');
}
```

---

## Artifact Collection Standards

### Required Artifacts Per Platform
| Platform | Artifacts | Retention |
|----------|-----------|-----------|
| **Playwright** | test-results/, playwright-report/, traces/, videos/, screenshots/ | 14 days (PR), 30 days (main) |
| **XCUITest** | .xcresult bundles, screenshots, logs | 14 days |
| **Espresso/UIAutomator** | HTML reports, screenshots, videos (if recorded) | 14 days |
| **BrowserStack** | Video, logs, network (HAR), screenshots, Percy diffs | Per plan |
| **Percy/Applitools** | Snapshots, diffs, approvals | Per plan |

### Artifact Naming Convention
```
<platform>-<suite>-<browser/device>-<timestamp>.<ext>
Examples:
web-regression-chromium-20240115-143022.zip
ios-smoke-iphone15-20240115-143022.xcresult
android-regression-pixel8-20240115-143022.html
visual-dashboard-web-20240115-143022.png
```

---

## Performance Budgets in CI

```yaml
# lighthouse-budget.json
{
  "ci": {
    "assert": {
      "assertions": {
        "categories:performance": ["error", { "minScore": 0.9 }],
        "categories:accessibility": ["error", { "minScore": 1.0 }],
        "categories:best-practices": ["warn", { "minScore": 0.9 }],
        "categories:seo": ["warn", { "minScore": 0.8 }]
      }
    }
  }
}
```

```typescript
// Playwright performance assertions
test('dashboard loads fast', async ({ page }) => {
  const start = Date.now();
  await page.goto('/dashboard');
  await page.waitForLoadState('networkidle');
  const loadTime = Date.now() - start;
  
  expect(loadTime).toBeLessThan(3000); // 3s budget
  
  // Core Web Vitals via Lighthouse or web-vitals library
  const metrics = await page.evaluate(() => {
    return new Promise(resolve => {
      new PerformanceObserver(list => {
        resolve(list.getEntries());
      }).observe({ entryTypes: ['largest-contentful-paint', 'first-input', 'layout-shift'] });
    });
  });
});
```

---

## Security & Secrets Management

### GitHub Actions
```yaml
# Store in repository/secrets:
# PERCY_TOKEN, BROWSERSTACK_USERNAME, BROWSERSTACK_ACCESS_KEY
# APPLITOOLS_API_KEY, CHROMATIC_TOKEN
# SAUCE_USERNAME, SAUCE_ACCESS_KEY

# Use environment protection rules for production secrets
environments:
  production:
    secrets:
      - DEPLOY_WEBHOOK_URL
```

### Never Commit
- API keys in code
- Service account JSON files
- Keystore files
- Provisioning profiles

---

## Monitoring & Alerting

### Test Health Metrics
| Metric | Target | Alert Threshold |
|--------|--------|-----------------|
| Smoke test duration | < 5 min | > 10 min |
| Regression duration | < 30 min | > 45 min |
| Flakiness rate | < 1% | > 3% |
| Test pass rate (main) | 100% | < 100% |
| Visual baseline drift | 0/month | > 5/month |
| Real device coverage | 90% users | < 80% |

### Slack/Teams Notifications
```yaml
# .github/workflows/notify.yml
- name: Notify on Failure
  if: failure()
  uses: 8398a7/action-slack@v3
  with:
    status: failure
    channel: '#ci-alerts'
    text: 'UI Tests Failed: ${{ github.workflow }} #${{ github.run_number }}'
    fields: repo,message,commit,author,action,eventName,ref,workflow
  env:
    SLACK_WEBHOOK_URL: ${{ secrets.SLACK_WEBHOOK_URL }}
```

---

## References

- GitHub Actions Documentation: https://docs.github.com/en/actions
- GitLab CI/CD: https://docs.gitlab.com/ee/ci/
- Jenkins Pipeline: https://www.jenkins.io/doc/book/pipeline/
- Bitrise: https://devcenter.bitrise.io/
- Azure DevOps Pipelines: https://learn.microsoft.com/en-us/azure/devops/pipelines/
- Playwright CI: https://playwright.dev/docs/ci
- BrowserStack CI: https://www.browserstack.com/docs/automate/ci-cd
- Percy CI: https://percy.io/docs/ci
- Knapsack Pro: https://knapsackpro.com/
- Gradle Managed Devices: https://developer.android.com/studio/test/gradle-managed-devices
- Xcodebuild CI: https://developer.apple.com/documentation/xcode/running-tests-from-the-command-line