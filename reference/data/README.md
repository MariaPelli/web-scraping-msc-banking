# Data representation, abstraction and variables

[Course overview](../../README.md) · [All chapters](../../README.md#course-navigation) · [Demo guide](../../demos/README.md)

## From a phenomenon to a record

An abstraction retains the aspects of a phenomenon needed for an intended operation. A data structure organises those aspects for access and transformation. Decide first what a row represents. A bank account, an end-of-day balance and a posting are different units of observation, even if all carry an account identifier.

| Organisation | Where the structure resides | Example |
|---|---|---|
| Structured | Explicit fields, types and relationships | A transaction table with an amount, currency and posting date. |
| Semistructured | Named or nested elements, sometimes with optional fields | JSON posts with labels and free text; XML messages with repeating items. |
| Unstructured for the intended query | Meaning must be extracted from content | A paragraph in an analyst report or an image embedded in a PDF. |

A format alone does not settle the classification. CSV can contain free text; XML and JSON can enforce a precise schema. A document database can store anything from uniform records to heterogeneous documents. Images have pixel dimensions, channels and numeric values even when a storage system treats them as opaque bytes. An image classifier may need scaling or standardisation and, depending on the model, either a flat vector or a spatial tensor.

## Types, containers and operations

| Representation | Useful operations and caveats |
|---|---|
| Integer, natural number | Count items; validate whether zero or negative values are allowed for the field. |
| Fixed-point decimal, floating point | Decimal preserves specified monetary precision. Floating point is useful for numerical computation with explicit tolerance and rounding rules. |
| Boolean, character, fixed/variable-length string | Map boolean tokens explicitly. Keep identifiers as text to preserve leading zeros. Fixed-width and variable-width strings have different storage semantics. |
| Array or list | Ordered elements. Arrays often have a shared type and compact storage; lists can support variable-length heterogeneous collections. |
| Table or DataFrame | Rows represent records and columns represent attributes, statistical variables or model features. A DataFrame index labels rows; uniqueness and stability must be checked before using it as a primary key. |
| Hash table, tree or graph | Look up items by key, navigate a hierarchy, or traverse many-to-many links. JSON documents and HTML DOMs naturally expose trees. |
| Spark RDD, DataFrame, Dataset | An RDD distributes a collection across partitions and supports transformations. A DataFrame adds named columns and a schema suitable for relational operations. The JVM Dataset API adds a typed interface in Scala and Java. PySpark commonly uses the DataFrame interface. |

**Example.** Preserve the text identifier `"0017"`, the numeric weight `0.35` and its unit separately. The pair `(fund_id, security_id)` identifies a holding only within one snapshot. Add the as-of date when storing several snapshots. A DataFrame column called `weight` cannot, by itself, tell another team whether 0.35 means 35% or 0.35%.

## Variables and modelling

Nominal categories have no inherent order. Ordinal categories have an order, while distances between adjacent classes can differ. Discrete quantitative variables count possible steps. Continuous quantities are measured on a continuum and stored at finite resolution. A symbolic variable can stand for either a category or a quantity; inspect its definition before choosing an encoding. Cardinality is the number of distinct values; comparing it with the row count helps identify sparse categories or near-identifiers.

**Examples.** Currency is nominal, a credit rating is ordinal, a transaction count is discrete and elapsed time is continuous in the underlying model. A timestamp stored to the nearest minute is discretised. A country code of 20 has no arithmetic interpretation simply because its type is integer.

A feature is an input available at prediction time. A target or label is the outcome to explain or predict. Check relevance, redundancy, leakage and timing. Some models are sensitive to collinearity; statistical independence of all features is not a universal requirement. For a categorical target the task may be classification; a numeric target may support regression.

| Currency | One-hot (CHF, EUR, GBP) | One-cold |
|---|---|---|
| CHF | 1, 0, 0 | 0, 1, 1 |
| EUR | 0, 1, 0 | 1, 0, 1 |
| GBP | 0, 0, 1 | 1, 1, 0 |

A binary indicator records membership. Whether membership influences a fitted outcome depends on the model, its coefficients, its interactions and the reference category. [Spark SQL and DataFrames](https://spark.apache.org/docs/latest/sql-programming-guide.html)

---

[Previous · ETF task](../../tasks/README.md) | [Next · Systems and CDC](../systems/README.md)
