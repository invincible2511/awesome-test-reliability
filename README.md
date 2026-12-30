# Awesome Test Reliability [![Awesome](https://awesome.re/badge.svg)](https://awesome.re)

> Help for tests that fail for no good reason, hide real bugs or take too long in CI.

A test suite is only useful when people trust it. This list collects explanations, research and tools for flaky tests, retries, quarantine, repeatable tests, test reports and faster test runs, for any language.

Every link was opened and checked before it was added. Commercial services have their own section. Corrections and suggestions are welcome, see [contributing](CONTRIBUTING.md).

<!--lint disable double-link-->

## Contents

- [Where to start](#where-to-start)
- [Introductions](#introductions)
- [How companies handle it](#how-companies-handle-it)
- [Research](#research)
- [Detection and quarantine](#detection-and-quarantine)
- [Commercial services](#commercial-services)
- [Retries](#retries)
- [Hidden state and test order](#hidden-state-and-test-order)
- [Repeatable tests](#repeatable-tests)
- [Test reports and history](#test-reports-and-history)
- [Fewer and faster tests](#fewer-and-faster-tests)
- [Books and talks](#books-and-talks)

## Where to start

| Your problem                                           | Look at                                                                                           |
| ------------------------------------------------------ | ------------------------------------------------------------------------------------------------- |
| A test sometimes fails and you do not know why         | [Introductions](#introductions), then [Hidden state and test order](#hidden-state-and-test-order) |
| It passes alone but fails with the others              | [Hidden state and test order](#hidden-state-and-test-order)                                       |
| It depends on the time, the network or a slow page     | [Repeatable tests](#repeatable-tests)                                                             |
| Red builds block everyone while you look for the cause | [Detection and quarantine](#detection-and-quarantine), [Retries](#retries)                        |
| You cannot see which tests fail most                   | [Test reports and history](#test-reports-and-history)                                             |
| The tests take too long                                | [Fewer and faster tests](#fewer-and-faster-tests)                                                 |
| You have to convince your team                         | [How companies handle it](#how-companies-handle-it), [Research](#research)                        |

## Introductions

- [Eradicating Non-Determinism in Tests](https://martinfowler.com/articles/nonDeterminism.html) - Common causes, how to treat them, and why to quarantine such tests in the meantime.
- [Test Flakiness: One of the main challenges of automated testing](https://testing.googleblog.com/2020/12/test-flakiness-one-of-main-challenges.html) - Causes sorted by where they sit: the test, the framework, the system under test or the environment. [Part two](https://testing.googleblog.com/2021/03/test-flakiness-one-of-main-challenges.html) gives a remedy for each.
- [Flaky tests in pytest](https://docs.pytest.org/en/stable/explanation/flaky.html) - Why they are a problem and which pytest features help.
- [Tests that sometimes fail](https://samsaffron.com/archive/2019/05/15/tests-that-sometimes-fail) - Real patterns from the Discourse code base and how its team works on them.
- [Avoiding intermittent tests](https://source.firefox.dev/docs/testing/intermittent/index.html) - Firefox guide to code that causes random failures, such as fixed timeouts.
- [Unhealthy tests](https://docs.gitlab.com/development/testing_guide/unhealthy_tests/) - GitLab guide to reproducing and debugging flaky tests.
- [Kubernetes: flaky tests](https://github.com/kubernetes/community/blob/main/contributors/devel/sig-testing/flaky-tests.md) - Contributor guide with the project's policy, ways to reproduce a flake, and quarantine.
- [Big test stability](https://developer.android.com/training/testing/instrumented-tests/stability) - Synchronization and other causes of unstable Android tests.

## How companies handle it

- [Google: Flaky tests and how we mitigate them](https://testing.googleblog.com/2016/05/flaky-tests-at-google-and-how-we.html) (2016) - How common flakiness is at Google and what is done about it.
- [Google: Where do our flaky tests come from?](https://testing.googleblog.com/2017/04/where-do-our-flaky-tests-come-from.html) (2017) - Which kinds of tests are more likely to be flaky.
- [Yelp: Auto-suppressing tests](https://engineeringblog.yelp.com/2017/08/auto-suppressing-tests-for-more-reliable-code-in-our-android-app.html) (2017) - Flaky Android tests are suppressed and a ticket goes to the owning team.
- [Dropbox: Athena](https://dropbox.tech/infrastructure/athena-our-automated-build-health-management-system) (2019) - A system that watches build health and handles flaky tests.
- [Shopify: The unreasonable effectiveness of test retries](https://shopify.engineering/unreasonable-effectiveness-test-retries-android-monorepo-case-study) (2019) - The arithmetic and the results of retrying failed tests.
- [Spotify: Methods for identifying and dealing with flaky tests](https://engineering.atspotify.com/2019/11/test-flakiness-methods-for-identifying-and-dealing-with-flaky-tests) (2019) - Showing test results to everyone, and checking tests before merge.
- [GitHub: Reducing flaky builds by 18x](https://github.blog/engineering/engineering-principles/reducing-flaky-builds-by-18x/) (2020) - Rerunning on the same code to tell flaky failures from real ones.
- [Meta: Probabilistic flakiness](https://engineering.fb.com/2020/12/10/developer-tools/probabilistic-flakiness/) (2020) - A score for how reliable each test is.
- [Slack: Handling flaky tests at scale](https://slack.engineering/handling-flaky-tests-at-scale-auto-detection-suppression/) (2022) - Automatic detection and suppression, with numbers before and after.
- [Airtable: Flaky tests in a large monorepo](https://medium.com/airtable-eng/how-airtable-manages-flaky-tests-in-a-large-scale-monorepo-5fe09922e90c) (2023) - Quarantined tests keep running, so their recovery is seen.
- [Uber: Flaky tests overhaul](https://www.uber.com/blog/flaky-tests-overhaul/) (2024) - One service that tracks flaky tests across several monorepos.
- [Atlassian: Taming test flakiness](https://www.atlassian.com/blog/how-we-build/taming-test-flakiness-how-we-built-a-scalable-tool-to-detect-and-manage-flaky-tests) (2025) - Detection, quarantine and ownership in one internal tool.

## Research

- [An Empirical Analysis of Flaky Tests](https://mir.cs.illinois.edu/marinov/publications/LuoETAL14FlakyTestsAnalysis.pdf) (2014) - Root causes, from 201 commits that likely fixed flaky tests in 51 projects.
- [DeFlaker](https://www.jonbell.net/publications/deflaker) - Marks a new failure as flaky when the test did not run any changed code.
- [iDFlakies](https://mir.cs.illinois.edu/winglam/publications/2019/LamETAL19iDFlakies.pdf) (2019) - A framework to detect and partly classify flaky tests, with a dataset of 422 Java tests.
- [Understanding Flaky Tests: The Developer's Perspective](https://arxiv.org/abs/1907.01466) (2019) - Classification by 21 professional developers of 200 flaky tests that they fixed.
- [A Study on the Lifecycle of Flaky Tests](https://www.microsoft.com/en-us/research/publication/a-study-on-the-lifecycle-of-flaky-tests/) (2020) - Flaky tests in Microsoft projects.
- [De-Flake Your Tests](https://research.google/pubs/de-flake-your-tests-automatically-locating-root-causes-of-flaky-tests-in-code-at-google/) (2020) - Finding the code that makes a test flaky, studied on 428 Google projects.
- [An Empirical Study of Flaky Tests in Python](https://arxiv.org/abs/2101.09077) (2021) - How common they are in Python and why.
- [FlakeFlagger](https://www.jonbell.net/preprint/icse21-flakeflagger.pdf) (2021) - Predicts flakiness without reruns, checked against 10,000 runs of 24 projects.
- [A Survey of Flaky Tests](https://philmcminn.com/publications/parry2021.pdf) (2021) - Reviews 76 papers on causes, costs, detection and repair. A good first paper.
- [Test Flakiness' Causes, Detection, Impact and Responses](https://arxiv.org/abs/2212.00908) (2022) - A review of both academic and practical sources.
- [Systemic Flakiness](https://arxiv.org/abs/2504.16777) (2025) - Flaky tests that fail together because they share a cause.
- [International Dataset of Flaky Tests](https://github.com/TestingResearchIllinois/idoft) - Detected and fixed flaky tests in Java and Python projects.

## Detection and quarantine

Open source tools that find flaky tests, or keep them from failing the build while somebody fixes them.

- [Captain](https://github.com/rwx-research/captain) - Command that retries failed tests, quarantines the tests you list and splits test files. Some features need the vendor's cloud. `MIT`.
- [flaketrap](https://github.com/invincible2511/flaketrap) - Self-hosted server and command that reads JUnit XML from any runner, finds flaky tests and quarantines them. By the maintainer of this list. `Apache-2.0`.
- [Flaky Test Handler](https://github.com/jenkinsci/flaky-test-handler-plugin) - Jenkins plugin that reruns failed tests and shows statistics, mainly for Git and Maven. `Apache-2.0`.
- [flaky-quarantine](https://github.com/nathaniel-bishop/flaky-quarantine) - GitHub Action and command that needs no server and keeps its state on a branch of your repository. `MIT`.
- [FlaPy](https://github.com/se2p/FlaPy) - Research tool that finds flaky tests in Python projects by rerunning them. `LGPL-3.0`.
- [pytest-xflaky](https://github.com/Tesorio/pytest-xflaky) - Collects pytest reports and opens pull requests that quarantine flaky tests. `MIT`.
- [Quarantine](https://github.com/flexport/quarantine) - Disables flaky RSpec tests until they are reliable again. Depends on the archived rspec-retry. `MIT`.
- [RSpec Tracer](https://github.com/avmnu-sng/rspec-tracer) - Tracks what each RSpec example depends on, reports flaky ones and can skip unaffected ones. `MIT`.

## Commercial services

- [Azure Pipelines](https://learn.microsoft.com/en-us/azure/devops/pipelines/test/flaky-test-management) - Marks flaky tests through reruns or your own detection.
- [Buildkite Test Engine](https://buildkite.com/docs/pipelines/configure/tests) - Detection, quarantine and test splitting.
- [BuildPulse](https://buildpulse.io/products/flaky-tests) - Reads JUnit XML to detect, rank and quarantine flaky tests.
- [CircleCI Test Insights](https://circleci.com/docs/guides/insights/insights-tests/) - Flags tests that failed and passed on the same commit.
- [Codecov Test Analytics](https://docs.codecov.com/docs/test-analytics) - Pull request comments that name failures known to be flaky.
- [Cypress Cloud](https://docs.cypress.io/cloud/features/flaky-test-management) - Detects, scores and reports flaky Cypress tests.
- [Datadog](https://docs.datadoghq.com/tests/flaky_management) - Quarantine, retries and checks that a fix worked.
- [Develocity](https://docs.develocity.ai/flaky-test-detection) - Flaky test detection for Gradle, Maven, Bazel and other builds.
- [Mergify Test Engine](https://docs.mergify.com/test-engine/) - Checks pull requests for flaky tests and quarantines them.
- [Semaphore](https://docs.semaphore.io/using-semaphore/tests/flaky-tests) - Dashboard of flaky tests from uploaded reports.
- [TeamCity](https://www.jetbrains.com/help/teamcity/investigating-and-muting-build-failures.html) - Assigning, investigating and muting failing tests.
- [Trunk](https://docs.trunk.io/flaky-tests/overview) - Detection, quarantine and tickets.

## Retries

A retry keeps the build green, but it can also hide a real bug. Prefer runners that report the first failure as well.

- [Bazel](https://bazel.build/docs/user-manual#flaky-test-attempts) - `--flaky_test_attempts` reports tests that pass later as FLAKY.
- [cargo-nextest](https://nexte.st/docs/features/retries/) - Retries and flaky test handling for Rust.
- [Cypress](https://docs.cypress.io/app/guides/test-retries) - Attempts, and which hooks run again.
- [gotestsum](https://github.com/gotestyourself/gotestsum) - Go test runner that can rerun failed tests and writes JUnit XML. `Apache-2.0`.
- [Gradle Test Retry](https://github.com/gradle/test-retry-gradle-plugin) - Retries failed tests in the same Gradle task. `Apache-2.0`.
- [Jest](https://jestjs.io/docs/jest-object#jestretrytimesnumretries-options) - The `jest.retryTimes` setting.
- [JUnit Pioneer](https://junit-pioneer.org/docs/retrying-test/) - `@RetryingTest` for JUnit Jupiter. `EPL-2.0`.
- [Maven Surefire](https://maven.apache.org/surefire/maven-surefire-plugin/examples/rerun-failing-tests.html) - `rerunFailingTestsCount`.
- [Microsoft.Testing.Platform](https://learn.microsoft.com/en-us/dotnet/core/testing/microsoft-testing-platform-retry) - Retry extension for .NET, with a limit on how many failures qualify.
- [Node.js test runner](https://nodejs.org/api/test.html) - Can rerun only the tests that failed before.
- [NUnit](https://docs.nunit.org/articles/nunit/writing-tests/attributes/retry.html) - The `Retry` attribute.
- [Playwright](https://playwright.dev/docs/test-retries) - Retries, and how workers restart after a failure.
- [pytest-rerunfailures](https://github.com/pytest-dev/pytest-rerunfailures) - Reruns failed pytest tests. `MPL-2.0`.
- [Vitest](https://vitest.dev/config/retry) - Retry count, delay and condition.

## Hidden state and test order

Tools that make a rare failure happen often enough to study it.

### Order and repetition

- [detect-test-pollution](https://github.com/asottile/detect-test-pollution) - Finds which pytest test makes another one fail. `MIT`.
- [Django](https://docs.djangoproject.com/en/stable/ref/django-admin/#cmdoption-test-shuffle) - `test --shuffle` runs tests in random order from a seed.
- [Go](https://pkg.go.dev/cmd/go#hdr-Testing_flags) - Shuffling and repeating tests with the flags `-shuffle` and `-count`.
- [GoogleTest](https://google.github.io/googletest/advanced.html) - Repeating and shuffling C++ tests.
- [minitest-bisect](https://github.com/minitest/minitest-bisect) - Shrinks a random Minitest failure to the few tests that cause it. `MIT`.
- [PHPUnit](https://docs.phpunit.de/en/13.0/textui.html) - Random, reverse and failed-first order.
- [pytest-randomly](https://github.com/pytest-dev/pytest-randomly) - Shuffles pytest tests and controls random seeds. `MIT`.
- [pytest-repeat](https://github.com/pytest-dev/pytest-repeat) - Repeats chosen pytest tests. `MPL-2.0`.
- [pytest-replay](https://github.com/ESSS/pytest-replay) - Replays the exact order that a parallel worker used. `MIT`.
- [RSpec bisect](https://rspec.info/features/3-13/rspec-core/command-line/bisect/) - Finds the smallest set of examples that reproduces a failure.

### Threads and unspecified behavior

- [Coyote](https://github.com/microsoft/coyote) - Explores the possible orders of concurrent C# code. `MIT`.
- [Go race detector](https://go.dev/doc/articles/race_detector) - Finds data races in Go programs and tests.
- [goleak](https://github.com/uber-go/goleak) - Fails Go tests that leave goroutines running. `MIT`.
- [Lincheck](https://github.com/JetBrains/lincheck) - Tests concurrent code on the JVM. `MPL-2.0`.
- [Loom](https://github.com/tokio-rs/loom) - Runs Rust tests under many possible thread orders. `MIT`.
- [NonDex](https://github.com/TestingResearchIllinois/NonDex) - Finds Java code that relies on unspecified behavior, such as the order of a HashMap. `MIT`.
- [rr chaos mode](https://robert.ocallahan.org/2016/02/introducing-rr-chaos-mode.html) - How the rr debugger changes thread scheduling to reproduce rare failures.
- [ThreadSanitizer](https://clang.llvm.org/docs/ThreadSanitizer.html) - Data race detector for C and C++.

## Repeatable tests

### Time

- [Go synctest](https://pkg.go.dev/testing/synctest) - Runs concurrent Go code with a fake clock.
- [libfaketime](https://github.com/wolfcw/libfaketime) - Changes the time that one program sees. `GPL-2.0`.
- [.NET TimeProvider](https://learn.microsoft.com/en-us/dotnet/standard/datetime/timeprovider-overview) - A clock that tests can replace.
- [Playwright Clock](https://playwright.dev/docs/clock) - Controls time inside browser tests.
- [Sinon fake-timers](https://github.com/sinonjs/fake-timers) - Fake timers and dates for JavaScript. `BSD-3-Clause`.
- [time-machine](https://github.com/adamchainz/time-machine) - Sets the current time in Python tests. `MIT`.
- [Timecop](https://github.com/travisjeffery/timecop) - Freezes and moves time in Ruby tests. `MIT`.

### Network and services

- [Mock Service Worker](https://github.com/mswjs/msw) - Mocks APIs for JavaScript in the browser and Node.js. `MIT`.
- [pytest-socket](https://github.com/miketheman/pytest-socket) - Blocks network calls in pytest, so hidden ones show up. `MIT`.
- [Testcontainers](https://testcontainers.com/) - Throwaway databases and other services in containers, for many languages.
- [VCR.py](https://github.com/kevin1024/vcrpy) - Records HTTP calls in Python tests and replays them. `MIT`.
- [WireMock](https://github.com/wiremock/wiremock) - Mocks HTTP services. `Apache-2.0`.

### Waiting

- [Awaitility](https://github.com/awaitility/awaitility) - Waits for a condition in Java instead of sleeping. `Apache-2.0`.
- [Playwright auto-waiting](https://playwright.dev/docs/actionability) - What Playwright checks before each action.
- [Selenium waits](https://www.selenium.dev/documentation/webdriver/waits/) - Race conditions in browser tests, and how to wait properly.

### Random data and builds

- [Bazel: hermeticity](https://bazel.build/basics/hermeticity) - Builds that do not depend on the machine, and how to find what breaks this.
- [fast-check: race conditions](https://fast-check.dev/docs/guides/detect-race-conditions/) - Finding race conditions in JavaScript with random schedules.
- [Hypothesis: flaky failures](https://hypothesis.readthedocs.io/en/latest/tutorial/flaky.html) - Why a property test must give the same result for the same input.

## Test reports and history

### Formats

- [Common Test Report Format](https://ctrf.io/) - Open JSON format for test reports.
- [JUnit XML format](https://llg.cubic.org/docs/junit/) - Description of the format and how Jenkins reads it.
- [JUnit XML format and examples](https://github.com/sembi-oss/junitxml) - Elements, attributes and common conventions, with examples.

### Viewers

- [Allure Report](https://github.com/allure-framework/allure2) - Reports for many languages. It can also [mark flaky tests](https://allurereport.org/docs/test-stability/) from their history. `Apache-2.0`.
- [GitLab unit test reports](https://docs.gitlab.com/ci/testing/unit_test_reports/) - JUnit results in merge requests.
- [Jenkins JUnit plugin](https://github.com/jenkinsci/junit-plugin) - JUnit results and their history in Jenkins. `MIT`.
- [JUnit Report Action](https://github.com/mikepenz/action-junit-report) - JUnit results as checks on GitHub pull requests. `Apache-2.0`.
- [Publish Test Results](https://github.com/EnricoMi/publish-unit-test-result-action) - GitHub Action that publishes unit test results. `Apache-2.0`.
- [ReportPortal](https://github.com/reportportal/reportportal) - Self-hosted server for test reports. `Apache-2.0`.
- [Test Reporter](https://github.com/dorny/test-reporter) - GitHub Action that shows results of several test frameworks. `MIT`.
- [Test Summary](https://github.com/test-summary/action) - GitHub Action that adds results to the job summary. `MIT`.

## Fewer and faster tests

### Background

- [The Rise of Test Impact Analysis](https://martinfowler.com/articles/rise-test-impact-analysis.html) (2017) - Choosing tests from the code that changed.
- [Predictive Test Selection](https://arxiv.org/abs/1810.05286) (2018) - How Facebook chooses tests with machine learning.
- [Spark Joy by Running Fewer Tests](https://shopify.engineering/spark-joy-by-running-fewer-tests) (2020) - Choosing tests by watching which code they run.

### Choosing tests

- [bazel-diff](https://github.com/Tinder/bazel-diff) - Lists the Bazel targets affected between two Git revisions. `BSD-3-Clause`.
- [Ekstazi](https://github.com/gliga/ekstazi) - Skips Java tests that a change does not affect. `Apache-2.0`.
- [Nx affected](https://nx.dev/docs/features/ci-features/affected) - Runs only the tasks that a pull request affects. `MIT`.
- [pytest-testmon](https://github.com/tarpas/pytest-testmon) - Runs the pytest tests affected by changed code. `MIT`.
- [STARTS](https://github.com/TestingResearchIllinois/starts) - Chooses Java test classes in Maven projects. `NCSA`.
- [target-determinator](https://github.com/bazel-contrib/target-determinator) - Finds the Bazel targets that changed between two commits. `Apache-2.0`.

### Splitting and parallel runs

- [CI::Queue](https://github.com/Shopify/ci-queue) - Shares Ruby tests between many workers through a queue. `MIT`.
- [Jest --shard](https://jestjs.io/docs/cli#--shard) - Runs one part of a Jest suite per machine.
- [parallel_tests](https://github.com/grosser/parallel_tests) - Runs RSpec, Test::Unit and Cucumber on several cores. `MIT`.
- [Playwright sharding](https://playwright.dev/docs/test-sharding) - Splits a Playwright suite over several machines.
- [pytest-split](https://github.com/jerry-git/pytest-split) - Splits a pytest suite into parts that take equally long. `MIT`.
- [pytest-xdist](https://github.com/pytest-dev/pytest-xdist) - Runs pytest tests in several processes. `MIT`.
- [split-tests-by-timings](https://github.com/r7kamura/split-tests-by-timings) - GitHub Action that splits test files by the times in JUnit XML. `MIT`.
- [TestProf](https://github.com/test-prof/test-prof) - Finds out why a Ruby test suite is slow. `MIT`.
- [Vitest performance](https://vitest.dev/guide/improving-performance) - Sharding and other ways to speed up Vitest.

## Books and talks

- [Software Engineering at Google, chapter 11](https://abseil.io/resources/swe-book/html/ch11.html) - Test sizes and what they mean for speed and reliability. Free online.
- [Software Engineering at Google, chapter 23](https://abseil.io/resources/swe-book/html/ch23.html) - Continuous integration and the value of test history. Free online.
- [The Secret Ingredient](https://speakerdeck.com/aridlehoover/the-secret-ingredient-how-to-understand-and-resolve-just-about-any-flaky-test) (2023) - RubyConf slides on understanding and fixing flaky tests.
- [Taming Flaky Tests](https://talkpython.fm/episodes/show/429/taming-flaky-tests) (2023) - Talk Python To Me interview with two researchers.
- [Test with Confidence](https://pyvideo.org/pycon-taiwan-2023/test-with-confidence-a-deep-dive-into-eliminating-flaky-tests-i.html) (2023) - PyCon Taiwan talk on root causes in Python tests.
