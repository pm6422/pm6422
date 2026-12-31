<a href="https://www.luixtech.com">
  <picture>
    <source media="(max-width: 600px) and (prefers-color-scheme: dark)" srcset="./assets/images/hero/hero-dark-small.svg">
    <source media="(max-width: 600px)" srcset="./assets/images/hero/hero-light-small.svg">
    <source media="(prefers-color-scheme: dark)" srcset="./assets/images/hero/hero-dark.svg">
    <img src="./assets/images/hero/hero-light.svg" width="100%" alt="Louis Lau, full-stack developer. Interface: React, TypeScript, Tailwind. Services: Go, Java, Spring Boot. Data: PostgreSQL, Redis, SQLite. Delivery: Docker, GitHub Actions.">
  </picture>
</a>

I'm the developer behind [LuixTech](https://www.luixtech.com), a family of self-hosted applications and the shared toolkits behind them. I work on every layer, from the database schema to the interface, and I run what I build in production.

## Activity

<picture>
  <source media="(max-width: 600px) and (prefers-color-scheme: dark)" srcset="https://raw.githubusercontent.com/pm6422/pm6422/output/stats-dark-small.svg">
  <source media="(max-width: 600px)" srcset="https://raw.githubusercontent.com/pm6422/pm6422/output/stats-light-small.svg">
  <source media="(prefers-color-scheme: dark)" srcset="https://raw.githubusercontent.com/pm6422/pm6422/output/stats-dark.svg">
  <img src="https://raw.githubusercontent.com/pm6422/pm6422/output/stats-light.svg" width="100%" alt="Contributions of the last year as a skyline, with active days, longest streak, stars and the languages of the public repositories.">
</picture>

## Applications

<table>
  <tr>
    <td width="88" align="center"><a href="https://github.com/pm6422/luix-db-admin"><img src="./assets/images/logo/luix-db-admin.svg" width="52" alt=""></a></td>
    <td>
      <a href="https://github.com/pm6422/luix-db-admin"><b>Luix DB Admin</b></a><br>
      A modern replacement for Adminer. Browse, query, edit and export PostgreSQL, MySQL and SQLite in the browser, and see the SQL of every edit before it runs.<br>
      <sub>Go · React · SQLite</sub>
    </td>
  </tr>
  <tr>
    <td width="88" align="center"><a href="https://github.com/pm6422/luix-scheduler"><img src="./assets/images/logo/luix-scheduler.svg" width="52" alt=""></a></td>
    <td>
      <a href="https://github.com/pm6422/luix-scheduler"><b>Luix Scheduler</b></a><br>
      Runs HTTP and SSH jobs on a schedule, with cron down to the second, retries, asynchronous callbacks, encrypted credentials and alerts.<br>
      <sub>Go · React · PostgreSQL</sub>
    </td>
  </tr>
  <tr>
    <td width="88" align="center"><a href="https://github.com/pm6422/luix-auth"><img src="./assets/images/logo/luix-auth.svg" width="52" alt=""></a></td>
    <td>
      <a href="https://github.com/pm6422/luix-auth"><b>Luix Auth</b></a><br>
      An OAuth 2.1 authorization server with social login, teams, role-based access control and security audit logs.<br>
      <sub>Java 25 · Spring Boot 4 · React · PostgreSQL</sub>
    </td>
  </tr>
</table>

## Libraries

| Library | What it provides |
| :--- | :--- |
| [**luix&#8209;ui**](https://github.com/pm6422/luix-ui) | React and Tailwind CSS components, from data tables to complete account pages, with a linter that keeps every app on the design system<br>`npm install @luixtech/ui` |
| [**luix&#8209;go**](https://github.com/pm6422/luix-go) | OIDC sign-in, sessions, accounts, encryption and database migrations for Go services<br>`go get github.com/pm6422/luix-go` |
| [**luix&#8209;spring&#8209;boot**](https://github.com/pm6422/luix-spring-boot) | The same sign-in, accounts and encryption for Java 25 and Spring Boot 4<br>`com.luixtech:luix-spring-boot-starter` |

## Under the hood

- **Two languages, one contract.** The Go and Java toolkits share the same sign-in API, the same AES-256-GCM format and the same 64-bit ID layout, so a service can move from one language to the other and keep its data.
- **Sign-in that ends everywhere.** Authorization Code flow with PKCE, sessions checked on every request, and back-channel logout: signing out of one LuixTech application signs you out of the others.
- **Careful with your data.** DB Admin won't save over a row that somebody else has changed, and asks before it runs an `UPDATE` or `DELETE` without `WHERE`.
- **Small footprint.** Luix Scheduler runs as one container next to PostgreSQL, with a Go memory limit of 64 MiB.
- **Tested against the real thing.** Integration tests start actual PostgreSQL and MySQL servers in containers.

## Stack

| Layer | Tools |
| :--- | :--- |
| **Interface** | React 19, TypeScript, Vite, Tailwind CSS 4, shadcn/ui, TanStack Query and Table |
| **Services** | Go, Java 25, Spring Boot 4, Spring Security, OAuth 2.1, OpenID Connect |
| **Data** | PostgreSQL 18, MySQL, SQLite, Redis Streams, jOOQ, sqlc, Liquibase, goose |
| **Delivery** | Docker, GitHub Actions, GHCR, Testcontainers |
