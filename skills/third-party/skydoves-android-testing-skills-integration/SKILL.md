---
name: skydoves-android-testing-skills-integration
description: Integration guide for SkyDoves Android Testing Skills (54 skills across 7 sets) into this project. Covers Compose UI testing, fundamentals, JVM tests, instrumentation, platform migration, ADB automation, and Kotlin test tooling.
author: research-based
version: 1.0.0
tags:
  - android-testing
  - skydoves
  - compose-testing
  - espresso
  - uiautomator
  - adb
  - jvm-tests
  - kotlin-test
  - agent-skills
---

# SkyDoves Android Testing Skills Integration

The [SkyDoves/android-testing-skills](https://github.com/skydoves/android-testing-skills) repository provides **54 agent skills** across 7 categorized sets, designed for AI coding agents (Claude Code, Android Studio Agent, Gemini) but readable by humans. Every API claim is grounded in `androidx/` file paths or authoritative external docs.

This skill explains how to integrate these skills into your project for comprehensive Android testing coverage.

---

## Skill Catalog Overview (54 Skills)

| Set | Skills | Coverage |
|-----|--------|----------|
| **compose/** | 25 | Jetpack Compose UI testing: finders, semantics matchers, assertions, gesture/key injection, test clock, idling resources, state restoration, Espresso interop, accessibility checks, audit, preview-driven development, on-device preview screenshot catalogs in CI, stability validation |
| **fundamentals/** | 5 | Testing pyramid, what to test, test doubles (fake/stub/mock/spy/dummy), Given-When-Then strategies, source set organisation |
| **kotlin/** | 1 | Kotlin-native test tooling: multiplatform `kotlin.test` library (`@Test`/`@BeforeTest`, `assert*`, `assertFailsWith`, `Asserter`, `kotlin("test")` JUnit4/JUnit5 capability) |
| **jvm-tests/** | 6 | JVM unit tests: JUnit4 setup, Mockito + mockito-kotlin, MockK, kotlinx-coroutines-test (`runTest`), Turbine for flows, Robolectric |
| **instrumentation/** | 6 | On-device tests: AndroidJUnit4 runner, ActivityScenario, FragmentScenario, Espresso, UIAutomator, Gradle Managed Devices |
| **platform/** | 1 | Platform-shipped test tooling: migrating off deprecated `android.test.*` classes (`ActivityInstrumentationTestCase2`, `AndroidTestCase`, `ServiceTestCase`, `MoreAsserts`, `TouchUtils`, `android.test.mock.*`) onto AndroidX Test |
| **adb/** | 10 | ADB-driven E2E: architecture, USB & wireless connection, app management, `am instrument`, input injection, screencap/screenrecord, logcat, file transfer, CI scripting |

---

## Integration Methods

### Method 1: Copy Skills to Project (Recommended for Offline Use)
```bash
# Clone the repository
git clone https://github.com/skydoves/android-testing-skills.git /tmp/skydoves-skills

# Copy needed skill sets to your project
cp -r /tmp/skydoves-skills/compose \
      /tmp/skydoves-skills/fundamentals \
      /tmp/skydoves-skills/kotlin \
      /tmp/skydoves-skills/jvm-tests \
      /tmp/skydoves-skills/instrumentation \
      /tmp/skydoves-skills/platform \
      /tmp/skydoves-skills/adb \
      skills/third-party/android-testing-skills/
```

### Method 2: Git Submodule (For Updates)
```bash
# Add as submodule
git submodule add https://github.com/skydoves/android-testing-skills.git skills/third-party/android-testing-skills

# Update when needed
git submodule update --remote skills/third-party/android-testing-skills
```

### Method 3: Reference in Agent Configuration
```json
// .cursor/rules/android-testing.mdc or similar
{
  "skills": [
    "skills/third-party/android-testing-skills/compose",
    "skills/third-party/android-testing-skills/instrumentation",
    "skills/third-party/android-testing-skills/adb"
  ]
}
```

---

## Skill Set Details & Usage

### 1. Compose Testing Skills (25 Skills)
**Location:** `skills/third-party/android-testing-skills/compose/`

Key skills include:
- `compose-finders` — `onNode`, `onNodeWithText`, `onNodeWithContentDescription`, `onNodeWithTag`
- `semantics-matchers` — `hasText`, `hasContentDescription`, `hasClickAction`, `isEnabled`, `isSelected`
- `gesture-injection` — `performClick`, `performScroll`, `performSwipe`, `performDrag`, `performTouchInput`
- `key-injection` — `performKeyPress`, `performKeyEvent`
- `test-clock` — `TestClock`, `advanceTimeBy`, `advanceUntilIdle` for coroutines/animations
- `idling-resources` — `ComposeIdlingResource`, `waitForIdle` for async operations
- `state-restoration` — `rememberSaveable`, `SaveableStateRegistry` testing
- `espresso-interop` — `ComposeView`, `IdlingRegistry` integration with Espresso
- `accessibility-checks` — `AccessibilityNodeInfo`, semantics tree validation
- `audit` — Automated Compose UI audit (semantics, state, performance)
- `preview-driven-development` — `@Preview` as test entry points
- `screenshot-catalogs` — On-device preview screenshot generation in CI
- `stability-validation` — `strongSkipping`, `stable` annotations verification

**Example Usage:**
```kotlin
// Using compose-finders + semantics-matchers
composeTestRule
    .onNodeWithContentDescription("Submit button")
    .assertExists()
    .assertIsEnabled()
    .performClick()

// Using test-clock for animation testing
testClock.advanceTimeBy(1000)
composeTestRule.onNodeWithText("Loaded").assertExists()

// Using idling-resources for network calls
val idlingResource = ComposeIdlingResource("network-call")
IdlingRegistry.getInstance().register(idlingResource)
// ... trigger network call
idlingResource.markIdle()
```

### 2. Fundamentals Skills (5 Skills)
**Location:** `skills/third-party/android-testing-skills/fundamentals/`

- `testing-pyramid` — Unit → Integration → UI test distribution (70/20/10)
- `what-to-test` — Critical paths, edge cases, regression, not implementation details
- `test-doubles` — Fake, Stub, Mock, Spy, Dummy — when to use each
- `given-when-then` — Structured test naming and organization
- `source-set-organisation` — `src/test` (JVM), `src/androidTest` (instrumented), `src/commonTest` (multiplatform)

### 3. Kotlin Test Skills (1 Skill)
**Location:** `skills/third-party/android-testing-skills/kotlin/kotlin-test/`

- Multiplatform `kotlin.test` library usage
- `@Test`, `@BeforeTest`, `@AfterTest`, `@Ignore`
- Assertions: `assertTrue`, `assertEquals`, `assertNull`, `assertFailsWith`
- `Asserter` for custom assertions
- JUnit4/JUnit5 capability via `kotlin("test")` dependency

### 4. JVM Tests Skills (6 Skills)
**Location:** `skills/third-party/android-testing-skills/jvm-tests/`

- `junit4-setup` — `@RunWith`, `@Rule`, `@ClassRule`, `TemporaryFolder`
- `mockito-kotlin` — `mock`, `spy`, `whenever`, `verify`, `argumentCaptor`
- `mockk` — `mockk`, `every`, `verify`, `capture`, `coEvery` (coroutines)
- `coroutines-test` — `runTest`, `TestScope`, `advanceUntilIdle`, `TestDispatcher`
- `turbine` — `Flow` testing: `test`, `assertCompleted`, `collect`, `toList`
- `robolectric` — `RobolectricTestRunner`, `Shadows`, `RuntimeEnvironment`

**Example:**
```kotlin
// coroutines-test
@Test
fun testFlow() = runTest {
    val result = viewModel.uiState.toList()
    assertEquals(expected, result)
}

// turbine
viewModel.events.test
    .assertCompleted()
    .assertValues(Event.Navigate, Event.ShowToast)

// mockk
val repo = mockk<Repository>()
coEvery { repo.getUser(any()) } returns Result.Success(user)
```

### 5. Instrumentation Skills (6 Skills)
**Location:** `skills/third-party/android-testing-skills/instrumentation/`

- `androidjunit4-runner` — `AndroidJUnit4`, `@RunWith`, `@SmallTest`/`@MediumTest`/`@LargeTest`
- `activityscenario` — `ActivityScenario.launch`, `onActivity`, `moveToState`
- `fragmentscenario` — `FragmentScenario.launchInContainer`, `onFragment`
- `espresso` — `onView`, `onData`, `ViewMatchers`, `ViewActions`, `ViewAssertions`
- `uiautomator` — `UiDevice`, `UiSelector`, `By`, `UiObject2`, cross-app
- `gradle-managed-devices` — `managedDevices`, `pixel8Api34`, device matrix in Gradle

**Example:**
```kotlin
// Espresso + UIAutomator hybrid
@Test
fun testCameraPermission() {
    // In-app: Espresso
    onView(withId(R.id.camera_button)).perform(click())
    
    // System dialog: UIAutomator
    val device = UiDevice.getInstance(InstrumentationRegistry.getInstrumentation())
    device.findObject(By.text("Allow")).click()
    
    // Back to app: Espresso
    onView(withId(R.id.preview)).check(matches(isDisplayed()))
}

// Gradle Managed Devices
// build.gradle.kts
android {
    testOptions {
        managedDevices {
            devices {
                create("pixel8_api34", ManagedVirtualDevice::class) {
                    device = "pixel_8"
                    apiLevel = 34
                    abi = "arm64"
                }
            }
        }
    }
}
// Run: ./gradlew pixel8Api34DebugAndroidTest
```

### 6. Platform Migration Skills (1 Skill)
**Location:** `skills/third-party/android-testing-skills/platform/legacy/migrating-from-android-test-classes/`

Migrates deprecated `android.test.*` classes to AndroidX Test:
- `ActivityInstrumentationTestCase2` → `ActivityScenario`
- `AndroidTestCase` → `ApplicationProvider.getApplicationContext()`
- `ServiceTestCase` → `ServiceController` / `bindService`
- `MoreAsserts` → `assertThat` (Truth) / `assertEquals` (JUnit)
- `TouchUtils` → Espresso `ViewActions`
- `android.test.mock.*` → `MockContext` / `Robolectric` shadows

### 7. ADB Skills (10 Skills)
**Location:** `skills/third-party/android-testing-skills/adb/`

- `architecture` — ADB daemon, shell, transport, authentication
- `connection` — USB (`adb devices`), wireless (`adb connect IP:5555`), pairing
- `app-management` — `adb install`, `adb uninstall`, `adb shell pm list packages`, `adb shell cmd package`
- `am-instrument` — `adb shell am instrument -w`, `adb shell am instrument -r`, test runner args
- `input-injection` — `adb shell input tap/swipe/text/keyevent`, `adb shell monkey`
- `screencap-screenrecord` — `adb shell screencap`, `adb shell screenrecord`, pull to host
- `logcat` — `adb logcat`, filters (`*:E`, `tag:V`), `logcat -d`, `logcat -c`
- `file-transfer` — `adb push/pull/sync`, `adb shell cp/mv/rm`, `content://` URIs
- `ci-scripting` — `adb wait-for-device`, `adb root`, `adb remount`, parallel device handling

**CI Example:**
```bash
# Wait for emulator
adb wait-for-device shell 'while [[ -z $(getprop sys.boot_completed) ]]; do sleep 1; done'

# Install test APKs
adb install -r app-debug.apk
adb install -r app-debug-androidTest.apk

# Run tests with sharding
adb shell am instrument -w \
  -r \
  -e numShards 4 \
  -e shardIndex 0 \
  com.example.test/androidx.test.runner.AndroidJUnitRunner

# Collect results
adb pull /sdcard/test-results/ ./test-results/

# Screenshot on failure
adb shell screencap -p /sdcard/failure.png
adb pull /sdcard/failure.png ./failure.png
```

---

## Recommended Skill Selection by Project Type

### Compose-Only Project
```
compose/ (all 25)
fundamentals/ (5)
kotlin/ (1)
jvm-tests/ (mockk, coroutines-test, turbine)
instrumentation/ (androidjunit4-runner, activityscenario, compose-interop)
```

### Mixed Views + Compose Project
```
compose/ (finders, matchers, gestures, test-clock, idling-resources, espresso-interop)
instrumentation/ (all 6)
fundamentals/ (5)
jvm-tests/ (all 6)
```

### Legacy Views Migration Project
```
platform/ (migrating-from-android-test-classes)
instrumentation/ (espresso, uiautomator, activityscenario, fragmentscenario)
fundamentals/ (5)
jvm-tests/ (robolectric, mockito, junit4)
adb/ (ci-scripting, am-instrument)
```

### CI/CD Automation Project
```
adb/ (all 10)
instrumentation/ (gradle-managed-devices, am-instrument)
compose/ (screenshot-catalogs)
```

### Team Learning Android Testing
```
fundamentals/ (all 5) — START HERE
kotlin/ (1)
jvm-tests/ (junit4-setup, mockito-kotlin)
instrumentation/ (androidjunit4-runner, activityscenario, espresso)
compose/ (finders, semantics-matchers, gesture-injection)
```

---

## Combining with Project Skills

This project already has these complementary skills in `skills/original/`:

| Project Skill | Complements SkyDoves |
|---------------|---------------------|
| `android-automation-testing-frameworks` | Framework selection (Espresso vs Appium vs Maestro) |
| `mobile-ui-testing-best-practices` | What to test on real devices (11 areas) |
| `visual-regression-testing` | Percy/Applitools for Compose screenshots |
| `accessibility-testing` | TalkBack/axe-android integration |
| `cross-platform-ui-testing-strategy` | Unified web+iOS+Android strategy |
| `ci-cd-ui-test-integration` | Pipeline integration for all test types |

**Usage Pattern:**
1. Use **project skills** for strategy, tool selection, CI/CD, cross-platform
2. Use **SkyDoves skills** for tactical Android implementation details
3. Reference both in agent prompts for comprehensive coverage

---

## Agent Prompt Examples

### For Compose UI Test Implementation
```
Use skills:
- skydoves-android-testing-skills-integration (compose set)
- compose-ui-testing-patterns (third-party)
- mobile-ui-testing-best-practices (original)
- visual-regression-testing (original)

Task: Implement Compose UI tests for the checkout flow with:
- Semantic finders for all interactive elements
- Test clock for animation verification
- Idling resources for network calls
- Accessibility assertions
- Percy visual regression at 3 viewports
```

### For CI/CD Pipeline Setup
```
Use skills:
- skydoves-android-testing-skills-integration (adb/ci-scripting, gradle-managed-devices)
- ci-cd-ui-test-integration (original)
- cross-platform-ui-testing-strategy (original)

Task: Set up GitHub Actions pipeline with:
- Smoke tests on every PR (emulator + simulator)
- Regression on merge (BrowserStack real devices)
- Gradle Managed Devices for parallel Android tests
- ADB scripting for screenshot collection on failure
```

### For Legacy Migration
```
Use skills:
- skydoves-android-testing-skills-integration (platform/migration)
- migrate-xml-views-to-jetpack-compose (third-party)
- android-automation-testing-frameworks (original)

Task: Migrate ActivityInstrumentationTestCase2 tests to:
- ActivityScenario + Espresso for View-based screens
- Compose test APIs for migrated Compose screens
- UIAutomator for system dialogs
```

---

## Keeping Skills Updated

```bash
# If using submodule
cd skills/third-party/android-testing-skills
git pull origin main
cd ../..

# If copied, re-copy periodically
# Check releases: https://github.com/skydoves/android-testing-skills/releases

# Watch for:
# - New Compose testing APIs (monthly)
# - AndroidX Test updates (quarterly)
# - AGP/AGP 9 changes (major versions)
# - New device form factors (foldables, tablets)
```

---

## References

- SkyDoves Android Testing Skills: https://github.com/skydoves/android-testing-skills
- SkyDoves Compose Performance Skills: https://github.com/skydoves/compose-performance-skills
- AndroidX Test Documentation: https://developer.android.com/training/testing/androidx-test
- Jetpack Compose Testing: https://developer.android.com/jetpack/compose/testing
- Espresso Documentation: https://developer.android.com/training/testing/espresso
- UIAutomator Documentation: https://developer.android.com/training/testing/ui-automator
- Gradle Managed Devices: https://developer.android.com/studio/test/gradle-managed-devices
- ADB Documentation: https://developer.android.com/studio/command-line/adb
- Kotlin Test: https://kotlinlang.org/api/latest/kotlin.test/
- MockK Documentation: https://mockk.io/
- Turbine Documentation: https://github.com/cashapp/turbine