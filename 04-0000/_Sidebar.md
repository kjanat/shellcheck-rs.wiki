### Wiki contents&ensp;<img height="15px" src="https://img.shields.io/badge/loc-04--0000-808080" alt="Location 04-0000">

<table align="center">
  <tr>
    <td align="center"><a href="03-Rust-port-performance" title="Previous page">⬅️</a></td>
    <td align="center"><a href="Home" title="Home">🏠</a></td>
    <td align="center"><a href="05-H2R-runtime-performance" title="Next page">➡️</a></td>
  </tr>
</table>

<a href="Home">Home</a>

<details>
<summary><a href="01-Repository-overview">1&ensp;Repository overview</a></summary>

&emsp;[1.1&ensp;Branches](01-Repository-overview#11-branches)<br>
&emsp;[1.2&ensp;Pull requests](01-Repository-overview#12-pull-requests)<br>
&emsp;[1.3&ensp;CI workflows](01-Repository-overview#13-ci-workflows)<br>
&emsp;[1.4&ensp;Tooling conventions](01-Repository-overview#14-tooling-conventions)<br>
&emsp;[1.5&ensp;Upstream Haskell architecture](01-Repository-overview#15-upstream-haskell-architecture)<br>

</details>

<details>
<summary><a href="02-Rust-port">2&ensp;Rust port</a></summary>

&emsp;[2.1&ensp;Layout](02-Rust-port#21-layout)<br>
&emsp;[2.2&ensp;The conformance harness](02-Rust-port#22-the-conformance-harness)<br>
&emsp;[2.3&ensp;Known parity facts](02-Rust-port#23-known-parity-facts)<br>
&emsp;[2.4&ensp;Rules for changing the port](02-Rust-port#24-rules-for-changing-the-port)<br>
&emsp;[2.5&ensp;Fast loops](02-Rust-port#25-fast-loops)<br>

</details>

<details>
<summary><a href="03-Rust-port-performance">3&ensp;Rust port performance</a></summary>

&emsp;[3.1&ensp;Starting point](03-Rust-port-performance#31-starting-point)<br>
&emsp;[3.2&ensp;Round 1: the quadratic CFG state](03-Rust-port-performance#32-round-1-the-quadratic-cfg-state)<br>
&emsp;[3.3&ensp;Round 2: the remaining CFG constant, hashing, dispatch](03-Rust-port-performance#33-round-2-the-remaining-cfg-constant-hashing-dispatch)<br>
&emsp;[3.4&ensp;What is next](03-Rust-port-performance#34-what-is-next)<br>
&emsp;[3.5&ensp;Methodology notes specific to this branch](03-Rust-port-performance#35-methodology-notes-specific-to-this-branch)<br>

</details>

<details open>
<summary><a href="04-H2R-compiler">4&ensp;H2R compiler</a></summary>

&emsp;[4.1&ensp;Pipeline](04-H2R-compiler#41-pipeline)<br>
&emsp;[4.2&ensp;Crates](04-H2R-compiler#42-crates)<br>
&emsp;[4.3&ensp;Milestones](04-H2R-compiler#43-milestones)<br>
&emsp;[4.4&ensp;Build and verification costs](04-H2R-compiler#44-build-and-verification-costs)<br>
&emsp;[4.5&ensp;Key mise tasks](04-H2R-compiler#45-key-mise-tasks)<br>

</details>

<details>
<summary><a href="05-H2R-runtime-performance">5&ensp;H2R runtime performance</a></summary>

&emsp;[5.1&ensp;Where the time went](05-H2R-runtime-performance#51-where-the-time-went)<br>
&emsp;[5.2&ensp;Representation](05-H2R-runtime-performance#52-representation)<br>
&emsp;[5.3&ensp;Landed packages](05-H2R-runtime-performance#53-landed-packages)<br>
&emsp;[5.4&ensp;Invariants](05-H2R-runtime-performance#54-invariants)<br>
&emsp;[5.5&ensp;Instruments built for the programme](05-H2R-runtime-performance#55-instruments-built-for-the-programme)<br>
&emsp;[5.6&ensp;What the census said](05-H2R-runtime-performance#56-what-the-census-said)<br>
&emsp;[5.7&ensp;Verification loops](05-H2R-runtime-performance#57-verification-loops)<br>

</details>

<details>
<summary><a href="06-Benchmark-harness">6&ensp;Benchmark harness</a></summary>

&emsp;[6.1&ensp;Files](06-Benchmark-harness#61-files)<br>
&emsp;[6.2&ensp;What makes the numbers trustworthy](06-Benchmark-harness#62-what-makes-the-numbers-trustworthy)<br>
&emsp;[6.3&ensp;CI design](06-Benchmark-harness#63-ci-design)<br>
&emsp;[6.4&ensp;Results](06-Benchmark-harness#64-results)<br>
&emsp;[6.5&ensp;Reading the report](06-Benchmark-harness#65-reading-the-report)<br>

</details>

<details>
<summary><a href="07-Working-method">7&ensp;Working method</a></summary>

&emsp;[7.1&ensp;A single living document per branch: PERF.md](07-Working-method#71-a-single-living-document-per-branch-perfmd)<br>
&emsp;[7.2&ensp;Measure first, pick packages from the profile](07-Working-method#72-measure-first-pick-packages-from-the-profile)<br>
&emsp;[7.3&ensp;Delegate packages to agents in isolated worktrees](07-Working-method#73-delegate-packages-to-agents-in-isolated-worktrees)<br>
&emsp;[7.4&ensp;Integrate in a fixed order, verify once as a whole](07-Working-method#74-integrate-in-a-fixed-order-verify-once-as-a-whole)<br>
&emsp;[7.5&ensp;One rebuild per round, and never build while measuring](07-Working-method#75-one-rebuild-per-round-and-never-build-while-measuring)<br>
&emsp;[7.6&ensp;A/B currency](07-Working-method#76-ab-currency)<br>
&emsp;[7.7&ensp;PR hygiene](07-Working-method#77-pr-hygiene)<br>
&emsp;[7.8&ensp;Reporting](07-Working-method#78-reporting)<br>

</details>

<details>
<summary><a href="08-Environment-and-pitfalls">8&ensp;Environment and pitfalls</a></summary>

&emsp;[8.1&ensp;Useful paths and commands](08-Environment-and-pitfalls#81-useful-paths-and-commands)<br>
&emsp;[8.2&ensp;Pitfalls met, and the fix](08-Environment-and-pitfalls#82-pitfalls-met-and-the-fix)<br>
&emsp;[8.3&ensp;Session rules that were stated by the user and should be kept](08-Environment-and-pitfalls#83-session-rules-that-were-stated-by-the-user-and-should-be-kept)<br>

</details>

<details>
<summary><a href="09-Open-items">9&ensp;Open items</a></summary>

&emsp;[9.1&ensp;rust-port](09-Open-items#91-rust-port)<br>
&emsp;[9.2&ensp;h2r-compiler](09-Open-items#92-h2r-compiler)<br>
&emsp;[9.3&ensp;bench](09-Open-items#93-bench)<br>
&emsp;[9.4&ensp;Housekeeping](09-Open-items#94-housekeeping)<br>

</details>

<table align="center">
  <tr>
    <td><a href="#idend"><strong>⬇️ End of page</strong></a></td>
  </tr>
</table>
