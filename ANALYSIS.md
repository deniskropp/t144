# Analysis of `linguistic_transform_demo.kl` using TAS

This document breaks down the `linguistic_transform_demo.kl` file, showing how its structure and components map directly to the Task-Agnostic Steps (TAS) defined in `TAS.json`.

---

### 1. Ingest Heterogeneous Sources
- **TAS Name:** `Ingest Heterogeneous Sources`
- **Description:** Load and unify data or artifacts from multiple formats, locations, or protocols.
- **Mapping in `linguistic_transform_demo.kl`:**
  The `main` block begins with `corpus = read("input.txt")`. This line directly corresponds to this TAS, as it reads an external data source (`input.txt`) into the system for processing. The `read` function is imported from the `io` library, showing a clear implementation of this step.

---

### 2. Declare External Dependencies
- **TAS Name:** `Declare External Dependencies`
- **Description:** Explicitly list and import reusable modules, libraries, or components.
- **Mapping in `linguistic_transform_demo.kl`:**
  The file starts with two import statements:
  ```kicklang
  import linguistic.core { apply, compose }
  import io { read, write }
  ```
  This is a direct implementation of declaring dependencies. It imports specific functions (`apply`, `compose`, `read`, `write`) from external modules (`linguistic.core`, `io`), making them available for use within the file.

---

### 3. Define Reusable Transformation Unit
- **TAS Name:** `Define Reusable Transformation Unit`
- **Description:** Create a self-contained, named processing block.
- **Mapping in `linguistic_transform_demo.kl`:**
  The `transform` blocks are perfect examples of this TAS. For instance:
  ```kicklang
  transform normalize_text {
      // ... implementation ...
  }
  ```
  This defines a reusable unit named `normalize_text` that encapsulates a specific data transformation. Other transforms like `extract_entities` and `sentiment_lemmatizer` follow the same pattern.

---

### 4. Specify Input-Output Contract
- **TAS Name:** `Specify Input-Output Contract`
- **Description:** Formally declare the expected type, shape, and semantics of data.
- **Mapping in `linguistic_transform_demo.kl`:**
  Inside each `transform` block, an explicit contract is defined using `input` and `output` declarations:
  ```kicklang
  transform normalize_text {
      input: string
      output: list<string>
      // ...
  }
  ```
  This clearly specifies that the `normalize_text` transform takes a `string` as input and produces a `list<string>` as output, enforcing a strict data contract.

---

### 5. Compose Multiple Transformations
- **TAS Name:** `Compose Multiple Transformations`
- **Description:** Orchestrate two or more existing transformation units into a higher-order pipeline.
- **Mapping in `linguistic_transform_demo.kl`:**
  The `analysis_pipeline` transform is a clear demonstration of this step. It doesn't define its own logic but instead composes other, smaller transforms:
  ```kicklang
  transform analysis_pipeline {
      // ...
      pattern => {
          norm_text = apply(input, normalize_text)
          ents = apply(input, extract_entities)
          sentiment_lemmas = apply(input, sentiment_lemmatizer)
          // ...
      }
  }
  ```
  This creates a more complex workflow by chaining together the `normalize_text`, `extract_entities`, and `sentiment_lemmatizer` transforms. The `compose` function is also imported, indicating composition is a first-class concept.

---

### 6. Apply Transformation to Data Source
- **TAS Name:** `Apply Transformation to Data Source`
- **Description:** Invoke a defined transformation on a concrete data artifact.
- **Mapping in `linguistic_transform_demo.kl`:**
  The `main` block shows this TAS in action:
  ```kicklang
  main {
      corpus = read("input.txt")
      normalized = apply(corpus, transform::normalize_text)
      // ...
  }
  ```
  Here, the `apply` function is used to execute the `normalize_text` transform on the `corpus` data source, producing a new, transformed data artifact called `normalized`.

---

### 7. Persist Transformation Results
- **TAS Name:** `Persist Transformation Results`
- **Description:** Write the output of a transformation to a durable location.
- **Mapping in `linguistic_transform_demo.kl`:**
  The `main` block also demonstrates how results are persisted:
  ```kicklang
  main {
      // ...
      normalized = apply(corpus, transform::normalize_text)
      write(normalized, "normalized_output.json")
      // ...
  }
  ```
  The `write` function takes the `normalized` data and saves it to an external file, `normalized_output.json`, making the results of the transformation durable.
