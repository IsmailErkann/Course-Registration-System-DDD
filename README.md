<div align="center">

  # University Course Registration System
  ### Object-Oriented Analysis and Design (OOAD) Project

  

  <p>
    Built with 🐍 <strong>Python</strong>, 🏗️ <strong>DDD Principles</strong> & 🏛️ <strong>Clean Architecture</strong>
  </p>

  <br>

  
</div>

---

## 🚀 Project Overview

This repository contains a comprehensive **Domain-Driven Design (DDD)** analysis and a **reference implementation** for a University Course Registration System. Moving beyond simple CRUD, this project solves complex academic logic such as **prerequisite chains**, **credit limit validations**, and **concurrency control** in course enrollments.

### 📂 Repository Structure

The project is structured to separate business logic from technical details:

* **`docs/`**: Detailed analysis reports and UML diagrams.
    * [**01-Requirements & Strategic Analysis**](docs/01-Requirements-and-Analysis.pdf): Use Cases, Bounded Contexts.
    * [**02-Tactical Design & Architecture**](docs/02-Tactical-Design-and-Architecture.pdf): Aggregate Design, Entity Relationships.
    * [**03-Detailed Design & Implementation**](docs/03-Detailed-Design-and-Patterns.pdf): Sequence Diagrams, Design Patterns.

* **`src/`**: The Core Implementation (Clean Architecture).
    * **`domain/`**: Pure business logic (Entities like `Student`, `CourseOffering`). No external dependencies.
    * **`service_layer/`**: Orchestration logic including **Unit of Work** and **Message Bus**.

## 🏗️ Architecture & Patterns

The codebase follows **Clean Architecture** principles to ensure maintainability and testability:

1.  **Domain-Centric:** The `domain` model is the heart of the system and depends on nothing.
2.  **Atomic Transactions:** The **Unit of Work (UoW)** pattern ensures that changes to multiple aggregates (e.g., Student credit & Course capacity) happen transactionally or not at all.
3.  **Event-Driven:** Side effects (like notifications) are decoupled using Domain Events (`StudentRegisteredEvent`) and handled via a **Message Bus**.

## 🛠️ Technologies Used
* **Language:** Python 3.x
* **Architecture:** Ports & Adapters (Hexagonal), DDD
* **Patterns:** Repository, Unit of Work, Observer (Domain Events)
* **Design Tools:** UML (Class & Sequence Diagrams)

---
*This project was developed as part of the Object-Oriented Analysis and Design course at Ege University.*
