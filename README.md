# Smart Banking Chatbot

An intelligent conversational virtual assistant built using the RASA framework and integrated with a web interface to provide responsive, direct customer support for banking services. The chatbot allows users to interact via text or voice, allowing them to verify account details, check balances, and perform safe backend database actions directly inside the chat environment.

---

## 📌 Project Overview

### Problem Statement
Traditional banking website interfaces require manual site navigation and complex lookups, which increase the time a customer spends searching for information and drives up support query volumes. Additionally, standard static keyword search systems offer low predictive accuracy when processing unstructured, natural human expressions.

### Strategic Objectives
* **Improve Usability:** Integrate a responsive chat-driven interface to lower lookup times and enhance overall user interaction cycles.
* **Intelligent Parsing:** Establish a processing pipeline capable of intent recognition and variable parameter extraction.
* **Database Automation:** Form backend connections using custom action servers to safely process user commands, balance inquiries, and direct ledger modifications.

---

## ⚙️ Core Modules

The software architecture is divided into clear operational modules managed by an administrator and registered clients:
* **Admin Dashboard:** Enables administrators to authenticate securely, oversee conversational logs, review registered site users, and manage machine learning algorithm training.
* **User Authentication Suite:** Handles new customer registration and profile sign-ins securely.
* **Conversational Interface:** The core chat window where authenticated clients query data or issue operational commands.

---

## 🛠️ Technology Stack

| Layer | Component | Description & Role |
| :--- | :--- | :--- |
| **NLP Framework** | RASA Open Source | Handles intent parsing (RASA NLU) and conversation tracking (RASA Core). |
| **Automation Core** | RASA Action Server | Hosts custom Python execution scripts to communicate with backend databases. |
| **Web Infrastructure**| Django Framework | Powers the primary web application routing, views, and authentication layers. |
| **Text & Analytics** | NLTK, Scikit-Learn | Conducts language scrubbing, feature engineering, and vectorization. |
| **Data Matrices** | NumPy, Pandas | Manages tabular input datasets and matrix operations. |
| **Classifiers** | Random Forest, SVM, KNN | Machine learning architectures evaluated for user query matching. |

---

## 🧠 Machine Learning & Processing Pipeline

### 1. Raw Text Pre-Processing
Before user messages reach the classification algorithms, the inputs go through a data-scrubbing pipeline to ensure consistency:
* Filtering out common stop-words and removing punctuation marks.
* Extracting structural text tokens and discarding short or non-alphabetic elements.
* Appying structural language normalization through **Porter Stemmer** and **WordNet Lemmatizer** algorithms.
* Mapping processed tokens into a high-density numerical array via a **TF-IDF Vectorizer** constrained to a maximum of 600 features.

### 2. Algorithmic Evaluation
To achieve reliable intent classification, multiple classification models were trained and benchmarked using a bank FAQs dataset:
* **Architectures Tested:** Random Forest, Support Vector Machines (SVM), and K-Nearest Neighbors (KNN).
* **Observation:** The **Random Forest classifier** produced the highest precision and prediction accuracy.
* **Justification:** Operating as an ensemble classifier composed of multiple collaborative decision trees minimized overfitting tendencies while maintaining fast performance during multi-user lookups.

---

## 🔄 System Architecture & Data Flow

The architecture operates sequentially across decoupled application components to handle transactions securely:
1. **Initiation:** A user inputs a standard query into the interface (e.g., *"Transfer 1000 Rupees to Account no 127"*).
2. **Forwarding:** The website transfers the raw text securely to the processing pipeline.
3. **Extraction:** The RASA engine extracts the primary user target (**Intent:** `transfer`) and parses key parameters (**Entities:** `acc_no: 127`, `amt: 1000`).
4. **Mutation:** The RASA Action Server uses custom Python routines to send targeted database queries to modify or query tables.
5. **Resolution:** Feedback statuses are routed back through the web pipeline, generating a clear text update in the chat window.

---

## 📈 Engineering Lifecycle (SDLC Process Model)

This project was built following the **SDLC Umbrella Model**, managing development through structured milestones:
1. **Requirements Gathering:** Refined project goals into formal functional parameters, cataloging operational data zones and user class hierarchies.
2. **Analysis & Feasibility:** Built comprehensive project structures and evaluated potential technical risks.
3. **Designing Stage:** Mapped entity-relationship configurations, functional hierarchies, interface layouts, and processing pseudocode.
4. **Development (Coding):** Produced functional code logic, built the online assistance layout, and constructed local verification code blocks.
5. **Integration & Testing:** Transferred software artifacts to an isolated verification environment to validate migration capabilities and execute test suites.
6. **Maintenance:** Established ongoing review routines, focusing on documentation analysis and structural system enhancements.
