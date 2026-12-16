---
name: "java-best-practices"
description: "House standards for Java naming, formatting, project structure, APIs, data modeling, errors, concurrency, security, testing, and review. Consult when creating or changing Java code."
version: "0.1.0"
created: "2026-12-11"
updated: "2026-12-11"
author:
  - "Josua Mittelstaedt"
references:
  - "Google"
  - "Oracle"
  - "Gradle"
  - "JUnit Team"
type: "reference"
status: "experimental"
---

# Java best practices

Write Java whose legal states, dependencies, effects, and failure behavior are clear from its types and structure. Follow the project's supported JDK, framework contracts, build system, formatter, and test conventions first. The defaults here settle choices the project leaves open. Apply changes within the task's scope; avoid unrelated style migrations.

This guide covers ordinary application and library code. Android, native images, persistence frameworks, and other constrained runtimes need their own compatibility checks. A server JDK feature being available does not establish support in those environments.

## Contents

- [Version and build contract](#version-and-build-contract)
- [Comments and documentation](#comments-and-documentation)
- [Formatting, names, and imports](#formatting-names-and-imports)
- [Packages and dependencies](#packages-and-dependencies)
- [Classes, methods, and APIs](#classes-methods-and-apis)
- [Values, nullability, and collections](#values-nullability-and-collections)
- [Control flow and streams](#control-flow-and-streams)
- [Errors and resource ownership](#errors-and-resource-ownership)
- [Concurrency and performance](#concurrency-and-performance)
- [Security and external boundaries](#security-and-external-boundaries)
- [Tests and enforcement](#tests-and-enforcement)
- [Review checklist](#review-checklist)

## Version and build contract

Read the build files before choosing syntax or APIs. Record the compilation JDK, minimum runtime, and test runtime separately. Examples below use Java 17 unless labeled otherwise; this example baseline does not prescribe an upgrade or the JDK for a new product. Choose a maintained JDK release supported by the deployment platform and dependencies.

Use a configured Java toolchain and a release target when cross-compiling. Setting source syntax and bytecode targets alone does not prevent calls to newer platform APIs. Test on the minimum supported runtime as well as any materially different production runtime.

Records and sealed types are available on the Java 17 example baseline. Virtual threads and pattern matching in `switch` require Java 21 or later without preview flags. Keep preview and incubator features out of the default production build; adopt them only through an explicit project decision covering compilation, runtime flags, and upgrade costs.

Use the existing Maven or Gradle wrapper. Pin build plugins, formatter versions, and dependency versions through the project's chosen mechanism. Avoid dynamic versions and release dependencies on snapshots. Keep the build JVM compatible with the wrapper and plugins; it may differ from the compilation toolchain. Verify wrappers and dependency artifacts through the repository's existing integrity controls.

## Comments and documentation

Keep authored Java code, tests, and examples free of explanatory comments, Javadoc, TODO markers, and inline suppression directives. Use domain names, small methods, explicit types, and behavior tests to explain the code. Put API contracts, rationale, operational instructions, and interoperability exceptions in external documentation.

Preserve required license notices and generated or third-party material. An established repository requirement for Javadoc or mandated tool directives takes precedence over this default. Document public behavior wherever that repository requires it, including units, nullability, ownership, side effects, thread safety, and exceptions. Fix diagnostic causes rather than adding broad suppressions; keep any unavoidable compatibility exception narrow and recorded outside the code.

## Formatting, names, and imports

Use the repository's formatter unchanged. For a new project without a style, default to the Google profile of `google-java-format`, pinned and shared by the editor and build. Let it determine wrapping and spacing; do not hand-align code or combine formatter profiles.

Use UTF-8, spaces, two-space block indentation, braces on the opening statement's line, and a 100-column limit under this default. Let the formatter handle its exceptions. Use braces for conditional and loop bodies, one statement per line, and no trailing whitespace.

Use explicit imports. Group static imports before ordinary imports, sort each group, and remove unused imports. Avoid wildcard imports, including static wildcards. Keep one top-level type per file with a matching filename.

| Element | Convention | Example |
| --- | --- | --- |
| Package | Lowercase, under an owned namespace | `org.example.billing` |
| Class, interface, record, enum | Upper camel case | `InvoiceRepository` |
| Method | Lower camel case, expressing an action or query | `calculateTotal`, `isExpired` |
| Field, parameter, local | Lower camel case, expressing meaning | `retryDelay` |
| Constant | Upper snake case for immutable constants | `MAX_ATTEMPTS` |
| Type parameter | Conventional short name or descriptive type name | `T`, `K`, `V`, `RequestT` |

A `static final` reference to mutable state is not an immutable constant. Avoid redundant prefixes, vague names such as `data` and `manager`, and misleading units. Prefer `Duration timeout` to a bare numeric timeout. Use the same domain vocabulary across APIs and tests.

## Packages and dependencies

Keep production code under `src/main/java`, tests under `src/test/java`, and resources in the corresponding resource directories unless the build establishes another layout. Mirror package names in directories. Never edit generated output as the source of a fix.

Group code around cohesive features or domains. Separate infrastructure adapters from domain behavior when their responsibilities differ. Use package-private visibility for implementation details; expose only the operations consumers need. Avoid default-package classes and general-purpose `util` packages that collect unrelated responsibilities.

Keep dependencies directed and acyclic. Domain rules should not depend on transport DTOs or database implementations. Translate external representations at adapters instead of exposing framework objects throughout the program. Introduce an interface for a meaningful boundary or substitutable behavior, not automatically for every class. Keep module exports narrow when the project uses the Java Platform Module System; do not introduce modules as incidental cleanup.

## Classes, methods, and APIs

Prefer composition and constructor injection. Make required collaborators explicit and reject invalid construction. Avoid mutable global state, hidden service lookups, and field injection unless a framework contract requires them. Use the narrowest visibility; keep fields private by default. Do not publish `this` before construction completes or invoke overridable behavior from constructors.

Give each method one coherent responsibility. Split a method when it mixes domain policy, I/O, and representation conversion. Use guard clauses to limit nesting. Replace unclear boolean argument combinations with meaningful types or distinct operations. Avoid arbitrary line-count limits and speculative abstraction layers.

Use `@Override` for overriding methods. Keep overloads together and make their behavior consistent. Do not add a generic exception, unchecked cast, or raw type merely to make a signature convenient. Use generics to express relationships; introduce wildcard variance when callers actually need it.

Treat public signatures as compatibility commitments. Consider source, binary, and serialized-format compatibility separately before changing them. Do not silently rename serialized fields or change nullability, ordering, exceptions, or units. Prefer explicit conversion and staged migration for existing consumers.

## Values, nullability, and collections

### Model valid states

Use records for transparent data aggregates whose component-based identity and accessors fit the contract. Validate invariants in construction. Records are shallowly immutable: final component references do not freeze referenced lists, arrays, or objects. Copy mutable inputs and avoid exposing mutable internals. Use an ordinary class when identity, lifecycle, hidden state, or framework requirements make a record unsuitable.

This complete Java 17 example belongs in `org/example/orders/OrderRequest.java`. Construction rejects blank identifiers and nonpositive quantities. Copying the tags protects against later changes to the caller's list; the string elements are immutable.

```java
package org.example.orders;

import java.util.List;
import java.util.Objects;

public record OrderRequest(String productId, int quantity, List<String> tags) {
  public OrderRequest {
    Objects.requireNonNull(productId, "productId");
    if (productId.isBlank()) {
      throw new IllegalArgumentException("productId must not be blank");
    }
    if (quantity <= 0) {
      throw new IllegalArgumentException("quantity must be positive");
    }
    tags = List.copyOf(tags);
  }
}
```

Use enums for finite named choices. Use sealed hierarchies when a closed set of alternatives makes invalid combinations unrepresentable. Avoid flag fields whose combinations require callers to rediscover hidden rules.

Implement `equals` and `hashCode` together for value classes; equal objects must have equal hashes. Keep equality-relevant state stable while an object is a hash key. Use `.equals` for value equality and `==` for primitives, enum constants, or intentional identity checks. Arrays need explicit content comparison when content equality is intended.

### Make absence explicit

Default internal references and return values to non-null. Validate required references at boundaries with `Objects.requireNonNull`. When interoperability requires null, isolate it and use the project's nullability annotations and checker consistently; annotations alone do not enforce a contract.

Use `Optional<T>` for a return value whose expected absence matters. Never return a null `Optional`. Default to ordinary typed fields and required parameters rather than optional wrappers in every position; preserve framework contracts where necessary. Prefer `map`, `flatMap`, `orElseThrow`, or an explicit branch over an unchecked `get`. Use `orElseGet` when fallback construction is expensive or has effects.

Return an empty collection for a successful query with no entries when the contract permits it. Keep absence, failure, and an empty successful result distinct. Do not hide a failed lookup behind a fabricated default.

### Choose representation and ownership

Use primitives when null is not meaningful. Use `BigDecimal` or a defined integer minor-unit representation for money, with currency and rounding policy explicit. Construct decimal quantities from decimal strings or suitable factories rather than a binary floating-point constructor. `BigDecimal.equals` includes scale; use `compareTo` for numerical comparison when scale is irrelevant. Define normalization before using decimal values as keys.

Use `java.time`: `Instant` for a point on the timeline, `LocalDate` for a calendar date, `Duration` for elapsed time, and `ZonedDateTime` when regional time-zone rules matter. Inject a `Clock` where behavior depends on now. Avoid implicit system zones in persistent values and protocols.

Declare collection interfaces where implementation details do not belong in the contract. Default to `ArrayList` for a mutable sequence and `HashMap` or `HashSet` where ordering is irrelevant. Choose ordered or sorted implementations when output depends on order; do not rely on hash iteration order.

Use `List.of` for fixed values and `List.copyOf` for an unmodifiable snapshot. Both reject null elements. An unmodifiable wrapper around an existing collection can reflect changes to its backing collection. Neither wrappers nor shallow copies make mutable elements immutable. Choose copies, views, and mutable results deliberately, and state ownership in API documentation.

## Control flow and streams

Use explicit types in public signatures. Use `var` for local variables when the initializer makes the type apparent; keep the type explicit when it communicates units, interface choice, or otherwise hidden meaning. Do not shorten a declaration at the expense of comprehension.

Choose a loop for early exits, stateful processing, effects, or several dependent steps. Choose a stream for a readable transformation or aggregation. Keep stream lambdas stateless and avoid mutating the source or a shared accumulator. Do not put required validation, persistence, or logging in `peek`: stream stages can be skipped when they do not affect the result.

Use `Stream.toList()` when an unmodifiable list is appropriate. Collect explicitly into a mutable implementation when mutation is required. Do not assume every collector produces the same mutability or ordering guarantees. Keep execution sequential unless measurement and the workload justify parallelism.

Prefer exhaustive switch expressions for finite value mapping when supported. Use pattern switches only on the configured language level. Handle unexpected external values at parsing boundaries; avoid catch-all defaults that conceal newly added domain variants. Avoid fall-through by using arrow cases where available.

## Errors and resource ownership

Reject invalid arguments with specific exceptions. Preserve the project's exception taxonomy. Use checked exceptions when the API deliberately requires callers to handle a recoverable condition; use unchecked exceptions for violated preconditions or domain failures according to the existing contract. Do not convert every failure to `RuntimeException`.

Catch an exception where code can recover, translate it to a meaningful boundary error, or report it once. Catch specific types. Preserve the cause when translating. Avoid empty catches, logging and rethrowing at every layer, and broad catches of `Throwable` or `Error` in application logic. Do not use assertions to validate external input.

The component that acquires a resource owns closing it unless ownership is explicitly transferred. Use try-with-resources for owned `AutoCloseable` resources, including file-backed streams. Do not close a caller-owned connection or process-wide client merely because it is closeable. Cleanup must not replace the primary failure with an unrelated return or exception.

This complete Java 17 example belongs in `org/example/io/TextFiles.java`. The method owns the reader, returns an empty result for an empty file, and propagates I/O failure to its caller.

```java
package org.example.io;

import java.io.BufferedReader;
import java.io.IOException;
import java.nio.charset.StandardCharsets;
import java.nio.file.Files;
import java.nio.file.Path;
import java.util.Optional;

public final class TextFiles {
  private TextFiles() {}

  public static Optional<String> readFirstLine(Path path) throws IOException {
    try (BufferedReader reader = Files.newBufferedReader(path, StandardCharsets.UTF_8)) {
      return Optional.ofNullable(reader.readLine());
    }
  }
}
```

Propagate `InterruptedException` when the method contract allows it. If an adapter must translate it, restore the interrupt flag with `Thread.currentThread().interrupt()` before translating or exiting. Do not restore it and continue the interrupted work. Treat cancellation as a separate outcome from ordinary failure.

## Concurrency and performance

Prefer immutable data and confined mutable state. A `final` reference does not make its object thread-safe, and `volatile` does not make a compound update atomic. Protect each shared invariant with one consistent lock or suitable concurrent operation. Use concurrent collections' atomic methods for combined read/update operations; a thread-safe map does not make an arbitrary sequence of calls atomic.

Give asynchronous work a lifecycle owner. Specify executor ownership, deadlines, cancellation, failure observation, and shutdown. Observe submitted task failures through their futures or another explicit reporting path. Do not launch work whose result and failure no component owns. Bound queues and downstream work; a timeout on waiting does not necessarily stop the underlying operation.

For Java 21 or later, consider virtual threads for many independent tasks dominated by blocking I/O. They improve concurrency capacity rather than CPU speed. Use a thread per task; do not pool virtual threads. Bound scarce resources such as database connections and remote-call concurrency separately. Avoid expensive per-thread caches that multiply across tasks. Check runtime-specific behavior before applying older advice about virtual-thread pinning.

Use an explicit executor for blocking asynchronous work instead of accidentally occupying a shared common pool. Keep CPU parallelism proportionate to available processors. Add concurrency only after identifying the bottleneck and defining acceptable memory, latency, throughput, and failure behavior.

Measure before optimizing. Profile representative workloads, including allocation and I/O. Use a proper JVM benchmark harness for small CPU measurements; naive elapsed-time loops can measure warmup and optimization artifacts. Keep performance assertions separate from correctness tests when environmental noise would make them unreliable.

## Security and external boundaries

Validate external data for structure, size, range, and permitted values before using it. Bound parsing, decompression, recursion, and queued work. Keep authorization checks close to the protected operation; validated data alone does not establish permission.

Use parameterized SQL for values and allowlists for dynamic identifiers. Avoid constructing executable expressions, class names, or shell commands from untrusted input. Constrain paths to approved locations with a policy that accounts for symlinks. Use explicit encodings and protocol rules rather than platform defaults.

Avoid native Java deserialization of untrusted data. Prefer constrained data formats with explicit schemas. If a legacy integration requires serialization, narrowly filter allowed classes and graph sizes and isolate the boundary; filtering does not eliminate every risk. Keep secrets and personal data out of logs, exception messages, and automatically generated `toString` output. Patch dependencies and JDKs through the project's update process.

## Tests and enforcement

Use the repository's test framework. For a new project, default to JUnit Jupiter with a compatible JUnit platform and build integration; choose a supported version against the test runtime. Keep unit tests in the same package as their subject when that allows testing without widening production visibility. Name tests after observable behavior, with distinct setup, action, and assertions.

Test invariants, boundary values, expected absence, exceptional outcomes, and relevant resource or cancellation behavior. Use parameterized tests for a meaningful family of inputs. Test the public behavior of value objects, including defensive copying where ownership matters. Avoid tests that duplicate implementation branches without asserting a contract.

Use integration tests for database, serialization, framework wiring, and other boundaries whose behavior a mock cannot establish. Mock external collaborators only where doing so clarifies the contract. Make clocks, randomness, and external services controllable. Use synchronization or bounded condition waiting for concurrent tests; arbitrary sleeps are unreliable evidence.

Run the existing verification entry point. Typical examples are `./mvnw verify` and `./gradlew check`; confirm that the relevant integration tests and checks are actually wired to those tasks. A passing command that discovers no tests is not sufficient verification.

Make formatting and compilation checks repeatable in CI. Add compatible static analysis for real risks, such as nullness and resource leaks, where the repository supports it. Keep one formatter responsible for layout and use other tools for distinct checks. Pin their versions, handle existing warnings deliberately, and avoid competing rule sets or blanket suppressions. Exclude generated and vendor files through configuration.

## Review checklist

Before handing off a Java change, confirm:

- Syntax, APIs, dependencies, and test tools fit the declared compilation and runtime contract.
- Formatting and imports match the pinned project profile.
- Names, types, visibility, and construction express the intended domain invariants.
- Nullability, collection ownership, equality, ordering, and units are deliberate.
- Errors preserve useful causes; resources and asynchronous work have clear owners.
- Shared state, limits, cancellation, and deadlines are appropriate to the workload.
- External boundaries validate input, enforce authorization, and protect sensitive data.
- Relevant behavior tests and configured build checks pass, with verification limits reported.
