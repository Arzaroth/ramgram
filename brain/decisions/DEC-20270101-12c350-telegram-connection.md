# DEC-20270101-12c350 Telegram connection

**Kind** Rule

**Status** active

**Who** The maintainer asked for the transport choices and temporary keys. The agent chose environment variables and a file for the proxy secret.

**When** 2027-01-01

**What** Read the route and key lifetime before login, serving with Telegram, logout and the live benchmark. Default to TCP and the permanent account key. Reject invalid combinations before connecting. Only WSS loads the system trust store. Each WSS connection has its own lock. The shared registry only adds, finds and removes handles. MTProxy reads a bounded file. Keep these settings out of the account file. The simulator ignores them.

**Why** The same settings reach the program and the launcher without putting a proxy secret in the command line. A broken route must not silently send traffic directly. An upload on one connection must let other connections fetch pages. The WSS refresh thread needs a stateless resolver because it can outlive the connection.

**Where** `src/chat/connection.blood`, `src/wss/provider.blood`, `src/main.blood`, `src/chat/telegram.blood`, `bench/telegram.blood`, `bench/package.blood`, `package.blood`, `package.lock`, `.repo/coverage`

**Tests** `src/chat/connection_tests.blood`, `src/chat/server_tests.blood`, `src/main_tests.blood`, `src/chat/telegram_tests.blood`, `src/wss/provider_tests.blood`

**Evidence** The adapter and its local TLS tests come from [Telegore 0.2.0](https://github.com/Arzaroth/telegore/tree/v0.2.0/wss). Blood 0.0.28 cannot fetch that workspace member separately. The adapter uses Blood's experimental TLS package.

**Revisit** When Blood can fetch the adapter directly, or when Telegore changes the provider interface.
