---
name: "flutter-best-practices"
description: "Build and review Flutter apps, widgets, packages and native integrations. Covers Dart, component libraries, layout, adaptive controls, network state, infinite scrolling, performance and delivery."
version: "0.1.0"
created: "2026-12-16"
updated: "2026-12-16"
author:
  - "Josua Mittelstaedt"
references:
  - "Flutter team"
  - "Dart team"
  - "Apple"
type: "reference"
status: "experimental"
---

# Flutter – Best Practices

Start with the behavior a user must be able to finish. For a searchable catalog, open a result, return to the same position, lose connectivity during pagination, retry and change the query while the retry is pending. Build that path before generalizing the components.

| Decision | Start here |
| --- | --- |
| New app or feature | [Project setup](#project-setup), [State ownership](#state-ownership) |
| Shared UI and resources | [Component libraries](#component-libraries), [Assets and localization](#assets-and-localization) |
| Geometry and platform behavior | [Layout and positioning](#layout-and-positioning), [Squircles](#squircles), [Liquid Glass](#liquid-glass) |
| Remote content | [API boundaries](#api-boundaries), [Loading and recovery](#loading-and-recovery), [Infinite scrolling](#infinite-scrolling) |
| Production checks | [Common flows](#common-flows), [Performance](#performance), [Verification and delivery](#verification-and-delivery) |

## Project setup

Inspect the pinned Flutter and Dart versions, platform minimums, flavors, CI commands, analyzer options, generated files and existing architecture. Use the repository SDK wrapper throughout. Check the lowest supported SDK before using a new symbol. A runtime platform branch still has to compile.

For a new mobile app, substitute your organization and supported platforms.

```sh
flutter doctor -v
flutter create --org com.example --platforms=ios,android catalog_app
cd catalog_app
flutter pub get
flutter devices
flutter run
```

Commit the application lockfile. For a reusable library, test the declared dependency range including lower bounds. Review package maintenance, license, platform implementations, accessibility, binary cost and migration path before adding a dependency. Prefer an SDK widget when it already covers the behavior. Keep one implementation of routing, dependency injection and state management per concern.

Build a small working feature against a fake repository, then replace the fake at the app entry point. Keep app startup short. Await configuration required for the first safe route and defer optional analytics, secondary tabs and speculative downloads. Provide recovery if essential initialization fails.

### Dart conventions

- Use `lower_snake_case.dart`, `UpperCamelCase` types and `lowerCamelCase` members. Prefer domain names such as `nextCursor` and `retryUpload`. Use named required parameters for independent values.
- Prefer final bindings, const constructors and immutable values. A final list still permits mutation. Publish unmodifiable copies and give value objects consistent equality and hash codes.
- Keep `dynamic` at decoding or interop boundaries. Narrow `Object?` with patterns. Use null for a defined absence and sealed variants for mutually exclusive outcomes. Handle every variant in a switch. Reserve `late` and `!` for proven lifecycle invariants.
- Return `Future<void>` from async commands. Await dependent work. Start independent requests together only when their failure and cancellation policies agree. Use `unawaited` only with explicit error handling and an owner for outstanding work.
- Adopt the project's lints and formatter. Keep generated files separate. Change schemas and rerun the documented generator when generated output is wrong.

## State ownership

Organize related changes together. For a catalog that also supplies a favorites screen, use this starting layout. Omit unused layers.

```text
lib/
  main.dart
  app/                 app.dart, router.dart, dependencies.dart
  features/catalog/    catalog_screen.dart, catalog_model.dart, widgets/
  features/favorites/  favorites_screen.dart, favorites_model.dart
  data/products/       products_api.dart, product_dto.dart, product_repository.dart
  domain/              product.dart
  ui/                  theme/, components/
test/                  mirror the behavior under test
```

Keep a feature's private data code inside that feature until another feature needs it. Construct services, repositories and screen models at their ownership boundaries. Inject dependencies through constructors. Share product records by ID through the repository. Keep result order, query and pagination in the screen model. Extract a use case when several screens coordinate the same business rule across repositories.

| Lifetime | Owner | Example |
| --- | --- | --- |
| One widget | State or a controller it creates | Focus, reveal password, animation |
| One route | Screen model using the existing state library or a Listenable | Query, result IDs, pending command |
| Session | Scoped repository | Cached products, account permissions |
| Process restart | Restoration or durable storage | Selected tab, unsent draft, queued write |

Render immutable snapshots and send user actions back as commands. Keep navigation, snackbars and focus changes in the view. Deliver each effect once. A rebuild can happen without a new action.

Create controllers and stable futures in `initState`. Use `didChangeDependencies` for inherited inputs and compare keys before fetching. In `didUpdateWidget`, detach old listeners before subscribing to changed inputs. Cancel timers, subscriptions and requests where supported. Dispose only objects you own. After an await, check `context.mounted` before using that context. Separately reject obsolete results in the model, even while the screen remains mounted.

Use stable `ValueKey(product.id)` values for movable siblings. Supply a key-to-index callback to lazy delegates when rows can reorder and retain state. Keep edits outside recyclable rows. Reserve GlobalKey for access or reparenting that cannot be expressed with data and callbacks.

## Component libraries

Start inside the app. Extract a package when multiple apps need the same contract or a separate team owns releases. Keep dependencies flowing from screens to components to theme values. A shared button should work in a test harness without an account, router or HTTP client.

```text
packages/ui/
  lib/ui.dart
  lib/src/theme/       palette.dart, roles.dart, spacing.dart, shapes.dart
  lib/src/components/  action_button.dart, status_panel.dart
  example/             component gallery
  test/                behavior, semantics and selected goldens
```

Export supported types from `ui.dart`. Keep implementation imports under `src` private to the package. Distribute assets with the owning package. Document defaults, migration steps and deprecated parameters before a breaking change.

1. Map raw colors and dimensions to roles such as surface, on-surface, destructive action and section gap. Use ColorScheme, TextTheme and component themes first. Use ThemeExtension with copyWith and lerp for additional roles that animate between themes.
2. Let parents choose placement, outer spacing and available width. Let components own internal padding, minimum targets, focus, contrast and state feedback. Prefer composition and slots over booleans for every screen variation.
3. Give each value one owner. A controlled selector takes a value and onChanged. An uncontrolled selector takes an initial value and owns later edits. Document how a reset works.
4. Keep a gallery with real long strings, missing images, light and dark themes, large text, RTL, keyboard focus, hover, pressed, busy, disabled and error cases. Review changes there before updating every screen.

For example, keep a localized label visible while saving. The screen owns the pending flag and guards the command against double submission. This Material component inherits button theming and disables activation while busy.

```dart
import 'package:flutter/material.dart';

enum ActionState { ready, saving, disabled }

class SaveButton extends StatelessWidget {
  const SaveButton({
    super.key,
    required this.state,
    required this.label,
    required this.savingLabel,
    required this.onSave,
  });

  final ActionState state;
  final String label;
  final String savingLabel;
  final VoidCallback onSave;

  @override
  Widget build(BuildContext context) => Semantics(
    liveRegion: state == ActionState.saving,
    child: FilledButton(
      onPressed: state == ActionState.ready ? onSave : null,
      child: Text(state == ActionState.saving ? savingLabel : label),
    ),
  );
}
```

## Assets and localization

Declare asset paths and font weights in pubspec.yaml. Include font licenses and only ship used variants. Place resolution variants beside the base image under folders such as `2.0x/` and `3.0x/`. For a package asset, use `Image.asset('assets/logo.png', package: 'ui')` with that path declared in the ui package.

Reserve image geometry with AspectRatio or tight constraints. Request a server thumbnail near the rendered physical size. For a 96 logical pixel thumbnail at 3×, aim for 288 pixels across. Use cacheWidth or cacheHeight where supported and preserve aspect ratio. Provide a same-size error fallback. Exclude decorative images from semantics and describe informative content once.

Use ARB messages and the project's localization generator. Pass typed placeholders, plural counts and complete sentences. Format currency, numbers and dates by locale with an explicit time-zone policy. Test long translations, bidirectional text and fallback glyphs. Respect system text scaling including nonlinear scaling.

## Layout and positioning

Parents pass constraints down, children choose a size within them and parents place children. Inspect the first unexpected constraint in DevTools before adding fixed dimensions. Use LayoutBuilder for local capacity and specific MediaQuery accessors for window properties.

| Need | Choose | Watch for |
| --- | --- | --- |
| Center a readable column | Align then ConstrainedBox with a maximum width | Tight parent constraints can force full width |
| Title with trailing action | Row with Expanded around the title | Let the title wrap or move the action below |
| Variable filters | Wrap with spacing and runSpacing | Horizontal scrolling can hide active choices |
| Header, grid and footer | One CustomScrollView with slivers | Avoid nested vertical lists and costly shrinkWrap |
| Badge over a photo | Sized photo as non-positioned Stack child, then PositionedDirectional | Positioned children do not size the stack |
| Menu anchored to a scrolling field | MenuAnchor or linked CompositedTransformTarget and Follower in an overlay | Dismiss on route change, restore focus and constrain to the visible window |
| Visual motion | Transform or a transition | Paint transforms leave the original layout space occupied |

Derive breakpoints from minimum usable widths. Two 280-wide cards with a 16 gap fit at 576 after outer padding. Switch to one column earlier if scaled labels need more room. For variable-height content use a list or rows with natural heights. A fixed grid aspect ratio can overflow at large text sizes.

Use EdgeInsetsDirectional and AlignmentDirectional for reading order. Keep physical coordinates for maps and canvases. Use SafeArea around controls while allowing background artwork to extend underneath. Let Scaffold handle the keyboard once. For a custom modal sheet, use a scrollable body and account for viewInsets.bottom where the parent has not already resized. Scroll focused fields into view.

An Expanded child needs a bounded main axis. In a scrolling column, remove the flex child or use SliverFillRemaining for remaining viewport space. For an independently scrolling list inside a bounded column, wrap the list in Expanded.

## Squircles

Use rounded rectangles for ordinary radii. For a continuous transition from edge to corner, use a rounded superellipse when available in the pinned SDK. This approximates a squircle. Match a supplied mathematical path separately when exact geometry matters.

```dart
Widget artwork(Widget image) => SizedBox.square(
  dimension: 72,
  child: ClipRSuperellipse(
    borderRadius: BorderRadius.circular(18),
    child: image,
  ),
);
```

Import the widgets library and pass an image with BoxFit.cover. Use RoundedSuperellipseBorder for a matching shaped Material on SDKs that expose it. Keep ink, border and clipping on the same shape. Paint elevation outside the clip. Skip clipping when only a filled background needs shaping. On older SDKs implement the component with ClipRRect and a rounded border. Compare corners at the smallest size and check taps near edges.

## Liquid Glass

Decide whether the requirement is a native system control, adaptive behavior or a translucent visual treatment. Inspect what the installed Cupertino widget actually renders on the target OS. An iOS target alone does not establish native material behavior.

- **Native fidelity.** Prefer a supported system control through an existing integration. For custom iOS 26 chrome, build with an SDK that exposes the API and gate SwiftUI `.glassEffect()` or UIKit `UIGlassEffect` with `if #available(iOS 26.0, *)`. Return a conventional control on older systems. Let standard controls supply their own material. Avoid applying glass twice.
- **Integration.** Keep one owner for navigation and selection. Wrap a coherent native surface in a platform view when necessary. Send stable action IDs and selected values through a typed bridge. Forward theme, accessibility and lifecycle changes. Test gesture arbitration, VoiceOver order, keyboard focus, disposal and composition cost on a device. Avoid a platform view per row.
- **Flutter treatment.** For a floating toolbar over changing content, clip the backdrop to its bounds, blur once and paint a contrast-preserving tint. Keep labels and icons sharp. For an opaque background use a solid surface. For blurring only a child use ImageFiltered.

With Material and `import 'dart:ui' as ui;`, pass an opaque themed surface and a foreground tested over the lightest and darkest content.

```dart
Widget toolbarSurface(Widget child, Color surface, {required bool opaque}) {
  final panel = ColoredBox(
    color: opaque ? surface : surface.withValues(alpha: 0.86),
    child: child,
  );
  return ClipRRect(
    borderRadius: BorderRadius.circular(24),
    child: opaque
        ? panel
        : BackdropFilter(
            filter: ui.ImageFilter.blur(sigmaX: 12, sigmaY: 12),
            child: panel,
          ),
  );
}
```

Treat these values as starting points. Use an opaque fallback for reduced transparency, insufficient contrast or excessive raster time. Read the native Reduce Transparency preference through the platform integration if the framework does not expose it. Observe changes while running. Handle reduced motion separately. Group compatible non-overlapping backdrop filters with BackdropGroup and BackdropFilter.grouped. Overlapping filters need separate keys. Check scrolling over video and platform views on each renderer.

## API boundaries

Build a typed request from endpoint, account scope, filters, sort order and cursor. Encode query parameters with Uri. Use an injected client with a defined lifetime, deadlines and cancellation where supported. Close it at the owning boundary. A timeout alone can leave underlying work running.

1. Let a service handle transport, headers and status codes. Decode successful responses according to the endpoint contract, including empty 204 bodies. Validate required fields, IDs, numeric units, timestamps and unknown enum values before exposing a model.
2. Let a repository map transport objects into domain values and coordinate local and remote data. Key caches by tenant, identity and query. Record freshness, invalidate affected entries after writes and clear private state on account changes. Use ETags when available and pair a 304 with its stored representation.
3. Return typed failures for offline, timeout, invalid data, authorization, validation, throttling and server errors. Keep diagnostics separate from localized messages. Record duration, status category and correlation ID. Redact tokens, private URLs and bodies.
4. Serialize token refresh across concurrent 401 responses. Replay at most once when safe and still in the same session. Handle 403 as an access decision. Respect Retry-After on 429. Use bounded exponential backoff with jitter for transient, replay-safe requests. Stop when the user leaves or the operation expires.
5. Protect writes with a pending guard. For a retryable order submission, persist one idempotency key per intent if the server supports it. Reconcile uncertain outcomes before resubmitting. For optimistic favorites, roll back only if the failed change still owns the current revision.

Use HTTPS and platform-backed storage for sensitive mobile credentials. Keep privileged keys on the server. Bundled configuration, build defines and obfuscation cannot keep client secrets. On web, account for browser credential policy and configure CORS on the server. Keep platform-only imports behind conditional implementations.

## Loading and recovery

Separate the presence of usable content from the operation in progress. For a one-shot read, cache the Future outside build and replace it when its input changes. For refresh, paging and writes, expose explicit operation state.

| Situation | Render | Recovery |
| --- | --- | --- |
| First request | Stable page shell and labeled progress or matching placeholders | Replace with content, empty state or a retry panel |
| Valid zero results | Explain the active query | Clear filters or create the first item |
| Refresh | Keep current rows and show small progress | Retain rows and show a dated stale notice if refresh fails |
| Append | One footer under existing rows | Retry the same cursor in place |
| Offline cache | Last usable snapshot and sync time | Revalidate on reconnect with duplicate requests suppressed |
| Save | Keep fields and disable duplicate submission | Preserve input, identify errors and focus the first invalid field |

Use determinate progress for known totals. Keep skeletons out of accessibility traversal, stop shimmer with reduced motion and announce meaningful transitions once. Never show another account's stale data. For pull-to-refresh, return the actual refresh Future and allow overscroll on short lists with AlwaysScrollableScrollPhysics.

## Infinite scrolling

Prefer an opaque cursor and deterministic server ordering with a unique tie breaker. For offset-only endpoints, advance by the server's consumed count before local deduplication. Use the documented end signal. A short page may have a successor.

The following Dart 3 model takes a fetch function bound to one immutable query. A null request cursor starts the query. A null response cursor ends it. Refresh supersedes any append and commits a replacement only after success. Replace and dispose the model on query or account changes. Supply a synchronous change callback such as a notifier's notifyListeners.

```dart
typedef Product = ({String id, String title});
typedef Page = ({List<Product> items, String? next});

class Feed {
  Feed(this.fetch, this.changed);

  final Future<Page> Function(String?) fetch;
  final void Function() changed;
  final _seen = <String>{};
  int _epoch = 0;
  bool _closed = false;
  String? _next;
  List<Product> rows = const [];
  bool started = false;
  bool busy = false;
  bool refreshing = false;
  Exception? error;

  bool get hasMore => !started || _next != null;

  Future<void> load({bool refresh = false}) async {
    if (_closed || refreshing || (!refresh && (busy || !hasMore))) return;
    final ticket = ++_epoch;
    final cursor = refresh ? null : _next;
    busy = true;
    refreshing = refresh;
    error = null;
    changed();
    try {
      final page = await fetch(cursor);
      if (ticket != _epoch) return;
      final next = page.next;
      if (!refresh && next != null && _seen.contains(next)) {
        throw const FormatException('Cursor cycle');
      }
      final byId = <String, Product>{
        if (!refresh)
          for (final item in rows) item.id: item,
        for (final item in page.items) item.id: item,
      };
      rows = List.unmodifiable(byId.values);
      if (refresh) _seen.clear();
      if (next != null) _seen.add(next);
      _next = next;
      started = true;
    } on Exception catch (failure) {
      if (ticket == _epoch) error = failure;
    } finally {
      if (ticket == _epoch) {
        busy = false;
        refreshing = false;
        changed();
      }
    }
  }

  void dispose() {
    _closed = true;
    _epoch++;
  }
}
```

The example keeps first position and latest payload for each ID. Treat public state as read-only in views. For production expose getters or immutable snapshots, map failures to user actions and cancel superseded I/O. For very long feeds, retain an ID index and bounded page window to avoid copying the entire history per append. Preserve a visible item anchor when evicting earlier pages.

### Connect the viewport

Use one controller per independently paged list. The following State method assumes a vertical forward list, a ScrollController named controller and the Feed above. Call it from a controller listener. Start the initial load explicitly.

```dart
void checkEnd() {
  if (!mounted ||
      !controller.hasClients ||
      feed.busy ||
      feed.error != null ||
      !feed.hasMore)
    return;
  final p = controller.position;
  if (!p.hasContentDimensions || p.viewportDimension <= 0) return;
  if (p.extentAfter < p.viewportDimension * 0.75) {
    feed.load();
  }
}
```

- Use ListView.builder with an extra footer slot or a SliverList and SliverToBoxAdapter. Keep a keyboard-accessible Load more action. Trigger from remaining distance, never from itemBuilder. Tune the threshold with observed scroll speed and fetch latency.
- After a successful page and on ScrollMetricsNotification, schedule a coalesced post-frame check once layout settles. A short first page or a resized window might never trigger a scroll listener. Bound automatic fills, for example to two additional pages per user action. Stop automatic chaining on zero new IDs and expose Load more. Apply this budget to every automatic trigger before calling checkEnd.
- On failure, suppress automatic retries. Wire the footer to load and a failed refresh action to load with refresh true. For a cursor cycle, offer a fresh query. Keep existing rows accessible.
- Reset scroll position on a new query. Preserve it for detail and back with a query-specific PageStorageKey. For restoration after eviction or process death, save the query and anchor ID and reload its neighborhood before restoring the offset.

## Common flows

| Flow | Implementation and failure case |
| --- | --- |
| Search | Debounce edits, respect composing text, submit immediately on explicit search and invalidate old work as soon as input changes. Clear pending timers on disposal. |
| Deep links | Use Navigator for local pushes. Use a declarative router for URL state, redirects or nested stacks. Recreate detail from an ID on cold start. Validate return destinations and test system back. |
| Tabs | Preserve independent navigation and scroll state when users switch contexts. Lazily create expensive tabs and pause hidden tickers or subscriptions. |
| Forms | Use Form and field validators for local constraints. Choose input actions and autofill hints. Associate server errors with fields and guard unsaved exits with PopScope. |
| Permissions | Ask at the action that needs access. Handle denial, limited access and settings return. Recheck on resume and offer a usable alternative. |
| Uploads | Validate size and type before upload and again on the server. Stream large files, expose cancellation and resume only with a server-confirmed offset. |
| Live updates | Own one subscription per scope. Pause or reconnect according to lifecycle, deduplicate event IDs and reconcile gaps after reconnect. |
| Offline editing | Persist the edit and queue entry atomically. Show pending and conflict states. Apply a documented merge policy and allow recovery from rejected changes. |

## Performance

Measure a reproducible interaction on representative hardware in profile mode. Use Flutter DevTools for mobile and browser performance tools for web. At 60 Hz each frame interval is about 16.7 ms and at 120 Hz about 8.3 ms. Inspect UI and raster work separately. Compare the same cold and warm runs after each change.

| Symptom | Inspect | Change to test |
| --- | --- | --- |
| Typing rebuilds the feed | Widget rebuilds and listener scope | Subscribe to selected state near the changing label. Hoist invariant children and use const where possible. |
| Scroll stalls on decode | CPU timeline and payload size | Reduce payloads. Move measured CPU-heavy parsing to an isolate on native. On web, compute runs on the current event loop. Consider chunking or a worker. |
| Raster spikes under a toolbar | Offscreen layers, blur area, opacity and clips | Compare a solid surface. Localize the filter. Add RepaintBoundary only for independently repainting expensive areas after measurement. |
| Memory grows after closing detail | Retained controllers, images, listeners and page history | Compare heap snapshots after repeated visits. Release owners and bound caches. |
| Slow list layout | Intrinsic passes and eagerly built children | Build lazily. Use itemExtent only for genuinely uniform heights across supported text scales. |

Use hot reload for layout iteration, hot restart for initialization changes and a full rebuild for native changes. Cache dependencies in CI by SDK and lockfile. Run focused tests during edits and the full relevant suite before delivery. Investigate stale generated outputs before clearing build caches.

## Verification and delivery

Run project equivalents from the package root. Include generated localization and code generation steps first when required. Adjust paths to existing directories.

```sh
dart format --output=none --set-exit-if-changed lib test
flutter analyze
flutter test
flutter test integration_test -d DEVICE_ID
```

- **Unit tests.** Use a fake client and controlled completions. Finish an old append after refresh, send duplicate IDs, repeat a cursor, fail and retry, dispose before completion and switch accounts. Assert request counts, order and absence of stale notifications.
- **Widget tests.** Exercise initial, empty, stale, failed and successful states. Resize a short viewport, enlarge text, switch direction and traverse by keyboard. Pump explicit durations for ongoing animations. Use stable fonts and fixed surfaces for selected golden tests.
- **Accessibility.** Verify accessible names, roles, values, focus order and announcements with TalkBack and VoiceOver. Target at least 48 logical pixels on Android and 44 points on iOS for touch controls. Check contrast, reduced motion and reduced transparency over real content.
- **Integration.** Cold-start a deep link, edit a form with the keyboard open, scroll through several pages, lose connectivity, recover and navigate back. Test the lowest supported OS and the newest native effect path on real hardware.
- **Release.** Confirm flavor, endpoint, permissions, signing, version and build number. Build only targeted artifacts, for example `flutter build appbundle --release`, `flutter build ipa --release` on a configured Mac or `flutter build web --release`. For web, verify direct URL reloads and base paths on the deployed host. Smoke-test the actual artifact, retain symbols for crash diagnosis and record untested targets.
