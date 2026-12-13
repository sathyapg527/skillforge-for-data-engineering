"""Assemble the ordered classroom sequence from source tracks and foundations."""

from __future__ import annotations

from typing import Any

from .track_catalog import SKILLS, _lesson, _quiz


def _reading(title: str, url: str, reason: str) -> dict[str, str]:
    return {"title": title, "url": url, "reason": reason}


CLASSES: list[dict[str, Any]] = []
_TRACKS_BY_ID = {skill["id"]: skill for skill in SKILLS}
_TRACK_CLASS_COUNTS: dict[str, int] = {}


def _add_class(
    class_id: str,
    unit: str,
    lesson: dict[str, Any],
    prerequisites: list[str],
    pre_reads: list[dict[str, str]],
    opening_question: str,
    discussion_prompt: str,
    outcomes: list[str] | None = None,
) -> None:
    concepts = lesson["concepts"]
    record = dict(lesson)
    record.update(
        {
            "id": class_id,
            "sequence": len(CLASSES) + 1,
            "unit": unit,
            "prerequisites": prerequisites,
            "pre_reads": pre_reads,
            "outcomes": outcomes or [concept["heading"] for concept in concepts],
            "classroom": {
                "opening_question": opening_question,
                "teaching_steps": [
                    {"heading": concept["heading"], "detail": concept["body"]}
                    for concept in concepts
                ],
                "live_demo_prompt": "Walk through the reference pattern in small steps. Ask learners to predict what each step will produce before running the lab.",
                "discussion_prompt": discussion_prompt,
                "recap": lesson["summary"],
            },
        }
    )
    CLASSES.append(record)


def _add_track_class(
    class_id: str,
    unit: str,
    title: str,
    track_id: str,
    prerequisites: list[str],
    pre_reads: list[dict[str, str]],
    opening_question: str,
    discussion_prompt: str,
) -> None:
    levels = ("basic", "intermediate", "advanced")
    level_index = _TRACK_CLASS_COUNTS.get(track_id, 0)
    if level_index >= len(levels):
        raise ValueError(f"Too many classes mapped to track {track_id}")
    _TRACK_CLASS_COUNTS[track_id] = level_index + 1
    lesson = dict(_TRACKS_BY_ID[track_id]["levels"][levels[level_index]])
    lesson["title"] = title
    _add_class(
        class_id,
        unit,
        lesson,
        prerequisites,
        pre_reads,
        opening_question,
        discussion_prompt,
    )


def _add_custom_class(
    class_id: str,
    unit: str,
    title: str,
    summary: str,
    concepts: list[tuple[str, str]],
    code_example: str,
    practice_type: str,
    prompt: str,
    starter_code: str,
    solution: str,
    hint: str,
    quiz: dict[str, Any],
    pre_reads: list[dict[str, str]],
    prerequisites: list[str],
    opening_question: str,
    discussion_prompt: str,
    outcomes: list[str] | None = None,
    expected_output: str = "",
) -> None:
    lesson = _lesson(
        title,
        summary,
        concepts,
        code_example,
        practice_type,
        prompt,
        starter_code,
        solution,
        hint,
        quiz,
        expected_output,
    )
    _add_class(
        class_id,
        unit,
        lesson,
        prerequisites,
        pre_reads,
        opening_question,
        discussion_prompt,
        outcomes,
    )


_add_custom_class(
    "data-foundations",
    "Data & Database Foundations",
    "How data is represented",
    "Build a shared vocabulary for records, fields, tables, identifiers, and relationships before studying code or data platforms.",
    [
        ("Rows and columns", "A row records one instance or event; columns describe its attributes. Agree on what one row represents before interpreting totals."),
        ("Keys and relationships", "A primary key identifies a row. A foreign key refers to another table so related facts can be combined without copying every description."),
    ],
    "customers(customer_id, name, country)\norders(order_id, customer_id, order_date, total_amount)",
    "sql",
    "Inspect five customer records and identify the row key and descriptive fields.",
    "SELECT customer_id, name, country\nFROM customers\n-- Keep a small, stable sample",
    "SELECT customer_id, name, country FROM customers ORDER BY customer_id LIMIT 5;",
    "Select the identifier and two descriptive columns, then order and limit the sample.",
    _quiz("What does one row in a table represent?", ["One record or event at the table's defined grain", "Every database at once", "A relationship between all tables"], 0, "A row represents one record at a defined grain; its meaning must be understood before aggregating it."),
    [_reading("SQLBolt: SELECT queries 101", "https://sqlbolt.com/lesson/select_queries_introduction", "A visual introduction to tables, rows, columns, and retrieving a few fields.")],
    [],
    "When you see a spreadsheet, how do you tell what one row represents?",
    "Why can copying customer names into every order row create consistency problems?",
    ["Describe a row's grain", "Recognize fields and keys", "Explain how two tables relate"],
)

_add_custom_class(
    "python-values",
    "Python Foundations",
    "Values, variables, and expressions",
    "Start Python from first principles: understand values, types, names, expressions, and the difference between displaying and calculating.",
    [
        ("Values and types", "Integers, decimal numbers, text, and True/False values have different types and support different operations."),
        ("Variables and expressions", "An assignment gives a value a name; expressions combine values and operators to produce a result."),
    ],
    "unit_price = 120.00\nquantity = 2\nsubtotal = unit_price * quantity\nprint(subtotal)",
    "python",
    "Calculate the total for two items priced at 120 and print the amount.",
    "unit_price = 120\nquantity = 2\n# Calculate and print the total\n",
    "unit_price = 120\nquantity = 2\nprint(unit_price * quantity)",
    "Assign the product of unit price and quantity to a variable or print it directly.",
    _quiz("Which symbol assigns a value to a Python variable?", ["=", "==", "=>"], 0, "A single equals sign assigns. A double equals sign compares two values."),
    [_reading("Python for Everybody: Variables, expressions, and statements", "https://www.py4e.com/html3/02-variables", "Beginner-friendly explanations of values, types, assignment, and names."), _reading("Python Tutorial: An informal introduction", "https://docs.python.org/3/tutorial/introduction.html", "An official reference for expressions, numbers, text, and basic list use.")],
    ["data-foundations"],
    "What kinds of values do we see in an order record, and how might their types differ?",
    "Why is storing a price as text risky when we need to calculate totals?",
    ["Recognize common Python value types", "Assign and reuse variables", "Evaluate simple expressions"],
    "240",
)

_add_custom_class(
    "python-control-flow",
    "Python Foundations",
    "Conditions, loops, and step-by-step logic",
    "Use conditions to make decisions and loops to repeat a small, understandable operation over data.",
    [
        ("Conditions", "A Boolean expression evaluates to True or False. An if/else branch chooses which block runs."),
        ("Loops", "A for loop processes each item in a collection. Predict the number of iterations and the value of the current item."),
    ],
    "for amount in [120, 45, 0]:\n    if amount > 0:\n        print(amount)",
    "python",
    "Print the positive values from a small list of transaction amounts.",
    "amounts = [120, -5, 45, 0]\n# Print each positive amount\n",
    "amounts = [120, -5, 45, 0]\nfor amount in amounts:\n    if amount > 0:\n        print(amount)",
    "Loop through the list and print only when the current amount is greater than zero.",
    _quiz("What does a for loop do in this example?", ["Runs its body once for each item", "Runs its body only when the list is empty", "Changes every item to text"], 0, "A for loop visits each item in the iterable in order."),
    [_reading("Python for Everybody: Conditional execution", "https://www.py4e.com/html3/03-conditional", "An accessible introduction to Boolean expressions and branches."), _reading("Python Tutorial: More control flow tools", "https://docs.python.org/3/tutorial/controlflow.html", "Official examples for if statements, for loops, and functions.")],
    ["python-values"],
    "How would you decide which records should be kept before loading them?",
    "What should happen to a record whose amount is zero or missing?",
    ["Write an if/else condition", "Trace a loop over a list", "Explain how branching affects output"],
    "120\n45",
)

_add_custom_class(
    "python-functions-collections",
    "Python Foundations",
    "Functions and core data structures",
    "Package repeated logic into functions and choose lists and dictionaries to represent small data sets clearly.",
    [
        ("Functions", "A function names a reusable operation, accepts inputs, and can return a result for the caller to use."),
        ("Collections", "Lists preserve an ordered collection of values; dictionaries map meaningful keys to values such as a customer id to a country."),
    ],
    "def total_amount(rows):\n    return sum(row['amount'] for row in rows)\n\nprint(total_amount([{'amount': 10}, {'amount': 25}]))",
    "python",
    "Write a reusable function that returns the total amount in a list of order dictionaries.",
    "orders = [{'amount': 12}, {'amount': 8}, {'amount': 5}]\n# Define and call total_amount\n",
    "orders = [{'amount': 12}, {'amount': 8}, {'amount': 5}]\ndef total_amount(rows):\n    return sum(row['amount'] for row in rows)\nprint(total_amount(orders))",
    "Define a function with a rows parameter, sum each amount, and print the returned total.",
    _quiz("When is a dictionary a useful representation?", ["When values should be looked up by a meaningful key", "When order must always be represented by row position only", "When every value is a database table"], 0, "A dictionary maps keys to values, making lookups by identifiers or names explicit."),
    [_reading("Python for Everybody: Functions", "https://www.py4e.com/html3/04-functions", "Beginner-friendly examples for defining and calling functions."), _reading("Python Tutorial: Data structures", "https://docs.python.org/3/tutorial/datastructures.html", "Official introduction to lists, dictionaries, and collection operations.")],
    ["python-control-flow"],
    "Which small operation might you need to repeat for every batch of records?",
    "When would you choose a dictionary rather than a list?",
    ["Define and call a function", "Use a list of records", "Use a dictionary keyed by a business identifier"],
    "25",
)

_add_custom_class(
    "sql-select",
    "SQL Foundations",
    "SELECT: choose rows and columns",
    "Read a relational table with SELECT and FROM, and understand that query results are a new view of stored rows.",
    [
        ("Project columns", "List only the columns needed for a question. This makes the result easier to understand and avoids pulling unnecessary data."),
        ("Result sets", "FROM identifies the source table; SELECT defines the columns in the result. Add a stable ORDER BY when a predictable order matters."),
    ],
    "SELECT customer_id, name\nFROM customers\nORDER BY customer_id;",
    "sql",
    "Return customer ids and names in a predictable order.",
    "SELECT customer_id, name\nFROM customers\n-- Add a stable order",
    "SELECT customer_id, name FROM customers ORDER BY customer_id;",
    "Select the two requested columns from customers and order by its key.",
    _quiz("Which clause names the table to read?", ["FROM", "SELECT", "ORDER BY"], 0, "FROM identifies the source table or query; SELECT chooses result columns."),
    [_reading("SQLBolt: SELECT queries 101", "https://sqlbolt.com/lesson/select_queries_introduction", "Practice selecting particular columns from one table."), _reading("Microsoft Learn: SELECT (Transact-SQL)", "https://learn.microsoft.com/en-us/sql/t-sql/queries/select-transact-sql?view=sql-server-ver17", "Official reference for SELECT and its query clauses.")],
    ["data-foundations"],
    "What question could a customer table answer if we select only names and countries?",
    "Why is SELECT * less appropriate for a production report than naming needed columns?",
    ["Use SELECT and FROM", "Choose columns for a question", "Order a result predictably"],
)

_add_custom_class(
    "sql-filter-order",
    "SQL Foundations",
    "Filter and sort with WHERE and ORDER BY",
    "Narrow a result to the rows relevant to a question, then make the output order explicit.",
    [
        ("WHERE", "A condition is evaluated for each row; only rows satisfying it appear in the result."),
        ("ORDER BY", "Sort using one or more columns. Add a unique key as a tie-breaker when repeatable ordering is important."),
    ],
    "SELECT order_id, order_date, total_amount\nFROM orders\nWHERE status = 'completed'\nORDER BY order_date, order_id;",
    "sql",
    "Find completed orders above 150 and sort them by amount.",
    "SELECT order_id, total_amount\nFROM orders\nWHERE status = 'completed'\n-- Add an amount filter and stable order",
    "SELECT order_id, total_amount FROM orders WHERE status = 'completed' AND total_amount > 150 ORDER BY total_amount, order_id;",
    "Combine both conditions with AND, then order by amount and order_id.",
    _quiz("Which clause filters rows before they appear in the query result?", ["WHERE", "ORDER BY", "FROM"], 0, "WHERE applies a search condition to input rows."),
    [_reading("SQLBolt: Queries with constraints", "https://sqlbolt.com/lesson/select_queries_with_constraints", "Hands-on introduction to WHERE conditions."), _reading("Microsoft Learn: SELECT (Transact-SQL)", "https://learn.microsoft.com/en-us/sql/t-sql/queries/select-transact-sql?view=sql-server-ver17", "Review WHERE and ORDER BY in the SQL Server SELECT syntax.")],
    ["sql-select"],
    "Which rows should be excluded from a completed-sales report?",
    "What could make two runs of a query return rows in a different order?",
    ["Filter rows with WHERE", "Combine conditions", "Use a stable sort key"],
)

_add_custom_class(
    "sql-aggregation",
    "SQL Foundations",
    "Summarize rows with aggregates",
    "Turn many detailed rows into a small business summary using COUNT, SUM, and GROUP BY.",
    [
        ("Aggregate functions", "COUNT, SUM, MIN, MAX, and AVG summarize a set of rows. Decide whether NULL values should be included in the business rule."),
        ("GROUP BY", "Grouping columns define one output row per distinct combination. Every selected nonaggregate expression must belong to the grouping."),
    ],
    "SELECT status, COUNT(*) AS order_count,\n       SUM(total_amount) AS amount\nFROM orders\nGROUP BY status;",
    "sql",
    "Count orders and sum their values for each order status.",
    "SELECT status, COUNT(*) AS order_count, SUM(total_amount) AS amount\nFROM orders\nGROUP BY status\n-- Add a stable sort",
    "SELECT status, COUNT(*) AS order_count, SUM(total_amount) AS amount FROM orders GROUP BY status ORDER BY status;",
    "Group orders by status, calculate both count and sum, then sort by status.",
    _quiz("What does GROUP BY country produce in a query with COUNT(*)?", ["One aggregate result per country", "One row for every database table", "A sort without aggregation"], 0, "GROUP BY partitions rows by country, and the aggregate is calculated for each group."),
    [_reading("SQLBolt: Queries with aggregates", "https://sqlbolt.com/lesson/select_queries_with_aggregates", "Learn aggregate functions and the reason for grouping."), _reading("Microsoft Learn: GROUP BY (Transact-SQL)", "https://learn.microsoft.com/en-us/sql/t-sql/queries/select-group-by-transact-sql?view=sql-server-ver17", "Official syntax and examples for grouped results.")],
    ["sql-filter-order"],
    "How could a manager compare order volume between countries?",
    "What is the difference between counting rows and summing an amount column?",
    ["Choose an aggregate for a business question", "Group rows at the desired output grain", "Explain NULL behavior in aggregates"],
)

_add_custom_class(
    "sql-joins",
    "SQL Foundations",
    "Relate tables with JOIN",
    "Combine normalized records through matching keys and predict how join type affects rows.",
    [
        ("Join keys", "A join condition connects a foreign key to the referenced primary key. Check the relationship cardinality to avoid multiplying measures."),
        ("Join behavior", "An inner join keeps matching rows; an outer join can retain unmatched rows from one side. Use aliases to make multi-table queries readable."),
    ],
    "SELECT o.order_id, c.name, o.total_amount\nFROM orders AS o\nJOIN customers AS c ON c.customer_id = o.customer_id;",
    "sql",
    "List completed order ids with customer names.",
    "SELECT o.order_id, c.name\nFROM orders o\nJOIN customers c ON c.customer_id = o.customer_id\nWHERE o.status = 'completed'\nORDER BY o.order_id;",
    "SELECT o.order_id, c.name FROM orders o JOIN customers c ON c.customer_id = o.customer_id WHERE o.status = 'completed' ORDER BY o.order_id;",
    "Join orders to customers using customer_id, then keep completed rows.",
    _quiz("What does the ON clause specify in a join?", ["How rows from the two sources match", "How the output is sorted", "Which database server runs the query"], 0, "ON expresses the relationship used to match rows across the joined sources."),
    [_reading("SQLBolt: Multi-table queries with JOINs", "https://sqlbolt.com/lesson/select_queries_with_joins", "A visual explanation of keys, normalization, and inner joins."), _reading("Microsoft Learn: FROM and JOIN (Transact-SQL)", "https://learn.microsoft.com/en-us/sql/t-sql/queries/from-transact-sql?view=sql-server-ver17", "Official JOIN syntax and supported table sources.")],
    ["sql-select", "sql-aggregation"],
    "Why can joining a one-to-many table change a sum?",
    "When should an analyst prefer a LEFT JOIN over an INNER JOIN?",
    ["Match related rows with keys", "Distinguish inner and outer joins", "Check join cardinality before aggregating"],
)

_add_custom_class(
    "sql-cte-windows",
    "SQL Foundations",
    "CTEs and window functions",
    "Structure multi-step analytical queries and calculate rankings without collapsing detail rows.",
    [
        ("CTEs", "A common table expression names a query result for the following statement, helping separate logical steps."),
        ("Window functions", "A window function calculates over related rows while keeping each input row. PARTITION BY resets the calculation by group; ORDER BY defines sequence."),
    ],
    "WITH ranked AS (\n  SELECT customer_id, order_id, order_date,\n         ROW_NUMBER() OVER (\n           PARTITION BY customer_id ORDER BY order_date DESC\n         ) AS rn\n  FROM orders\n)\nSELECT customer_id, order_id, order_date\nFROM ranked WHERE rn = 1;",
    "sql",
    "Return the most recent order for each customer.",
    "WITH ranked AS (\n  SELECT customer_id, order_id, order_date,\n         ROW_NUMBER() OVER (PARTITION BY customer_id ORDER BY order_date DESC) AS rn\n  FROM orders\n)\nSELECT customer_id, order_id, order_date\nFROM ranked\nWHERE rn = 1\nORDER BY customer_id;",
    "WITH ranked AS (SELECT customer_id, order_id, order_date, ROW_NUMBER() OVER (PARTITION BY customer_id ORDER BY order_date DESC) AS rn FROM orders) SELECT customer_id, order_id, order_date FROM ranked WHERE rn = 1 ORDER BY customer_id;",
    "Rank orders newest-first within each customer, then keep rank one.",
    _quiz("How does ROW_NUMBER() OVER (PARTITION BY customer_id ...) behave?", ["It assigns a sequence within each customer's rows", "It groups the output into one row per customer", "It sorts the stored table permanently"], 0, "A window function numbers rows within each partition but does not collapse them."),
    [_reading("Microsoft Learn: Common table expressions", "https://learn.microsoft.com/en-us/sql/t-sql/queries/with-common-table-expression-transact-sql?view=sql-server-ver17", "Review the scope and syntax of a CTE."), _reading("Microsoft Learn: SELECT (Transact-SQL)", "https://learn.microsoft.com/en-us/sql/t-sql/queries/select-transact-sql?view=sql-server-ver17", "Use the query-clause links to explore window and ordering syntax.")],
    ["sql-joins"],
    "How would you find the latest event for every customer without losing the other order rows?",
    "When might a CTE make a complex query easier to review?",
    ["Break a query into named logical steps", "Use PARTITION BY for group-specific ranking", "Distinguish windows from aggregation"],
)

_add_custom_class(
    "python-csv-json",
    "Python for Data",
    "Read structured files with Python",
    "Move from in-memory values to common interchange formats and preserve types and field names during ingestion.",
    [
        ("CSV", "CSV stores tabular records as text. Use Python's csv module to respect headers and quoting instead of splitting lines by commas."),
        ("JSON", "JSON represents objects, arrays, strings, numbers, booleans, and null. Validate expected keys and types when parsing external records."),
    ],
    "import csv\nfrom pathlib import Path\n\nwith Path('orders.csv').open(newline='') as source:\n    for row in csv.DictReader(source):\n        print(row['order_id'], row['status'])",
    "python",
    "Parse a small CSV string and calculate the total amount from its rows.",
    "csv_text = 'order_id,amount\\n1,120\\n2,45\\n'\n# Use csv.DictReader and print the summed amount\n",
    "import csv\nfrom io import StringIO\ncsv_text = 'order_id,amount\\n1,120\\n2,45\\n'\nrows = csv.DictReader(StringIO(csv_text))\nprint(sum(int(row['amount']) for row in rows))",
    "Wrap the string in StringIO, read rows with DictReader, convert amount text to int, then sum.",
    _quiz("Why is csv.DictReader preferable to splitting a CSV line on commas?", ["It handles headers and CSV quoting rules", "It automatically validates every business rule", "It converts every source to a database"], 0, "The csv module handles separators, quoted values, and headers more reliably than manual string splitting."),
    [_reading("Python Tutorial: Input and output", "https://docs.python.org/3/tutorial/inputoutput.html", "Official examples for reading and writing data in Python."), _reading("Python standard library: csv", "https://docs.python.org/3/library/csv.html", "Reference for CSV readers, writers, and DictReader.")],
    ["python-functions-collections", "sql-joins"],
    "What could go wrong if an ingestion script assumes every CSV has the same columns?",
    "How should an API or file pipeline respond to a missing required field?",
    ["Read CSV with headers", "Understand JSON objects and arrays", "Validate fields and types at input boundaries"],
    "165",
)

_add_custom_class(
    "python-numpy-pandas",
    "Python for Data",
    "Tabular analytics with NumPy and pandas",
    "Connect core Python to array and dataframe libraries only after learners understand values, collections, functions, and tabular data.",
    [
        ("NumPy arrays", "NumPy arrays hold typed n-dimensional data and support vectorized operations; shape and dtype are important when preparing numerical data."),
        ("pandas DataFrames", "A DataFrame is a labeled, tabular structure for selecting, filtering, combining, and summarizing data. Inspect types and missing values before analysis."),
    ],
    "import numpy as np\nimport pandas as pd\n\namounts = np.array([120, 45, 55])\norders = pd.DataFrame({'amount': amounts})\nprint(orders['amount'].sum())",
    "python",
    "Use core Python to filter valid numeric values before moving on to optional array/dataframe libraries.",
    "values = [120, None, 45, -1, 55]\n# Print the sum of non-negative numeric values\n",
    "values = [120, None, 45, -1, 55]\nvalid = [value for value in values if isinstance(value, (int, float)) and value >= 0]\nprint(sum(valid))",
    "Filter out None and negative values, then aggregate the remaining numbers. The local lab uses standard Python; NumPy/pandas are pre-read concepts.",
    _quiz("What prerequisite should learners have before using NumPy or pandas effectively?", ["Core Python values, collections, functions, and basic tabular data", "Power BI workspace administration", "Advanced Fabric capacity management"], 0, "These libraries build on Python fundamentals and data-shape concepts."),
    [_reading("NumPy: Quickstart", "https://numpy.org/doc/stable/user/quickstart.html", "Array shape, dtype, and vectorized operations; it assumes some Python knowledge."), _reading("pandas: Getting started tutorials", "https://pandas.pydata.org/docs/getting_started/intro_tutorials/index.html", "Hands-on reading and writing, selecting, combining, and summarizing tabular data.")],
    ["python-csv-json", "sql-aggregation"],
    "What changes when the same tabular work grows beyond a short Python list?",
    "When would NumPy arrays fit better than a pandas DataFrame?",
    ["Connect Python collections to arrays", "Recognize DataFrame operations", "Check shape, type, and missing values before analysis"],
    "220",
)

_add_custom_class(
    "pyspark-dataframes",
    "Python & PySpark",
    "PySpark DataFrames and transformations",
    "Build on Python, tabular data, and SQL joins to learn how Spark DataFrames transform data across a distributed engine.",
    [
        ("Spark DataFrames", "A PySpark DataFrame is a distributed, schema-aware table. Define or inspect its schema and use DataFrame operations such as select, filter, join, and groupBy."),
        ("Lazy transformations", "Transformations describe a plan but usually do not execute immediately. Actions such as show, count, and write trigger computation."),
        ("Driver-safe results", "Avoid collecting an unbounded DataFrame to the driver. Keep large results distributed and return only bounded samples or aggregates."),
    ],
    "from pyspark.sql import functions as F\n\n# Fabric provides an active Spark session as `spark`.\norders = spark.createDataFrame(\n    [(101, \"complete\", 125.0), (102, \"pending\", 75.0), (103, \"complete\", 40.0)],\n    \"order_id INT, status STRING, amount DOUBLE\",\n)\nsummary = (\n    orders.filter(F.col(\"status\") == \"complete\")\n    .groupBy(\"status\")\n    .agg(F.sum(\"amount\").alias(\"total_amount\"))\n)\nsummary.show()",
    "python",
    "Filter completed orders and total their amounts in a local Python list, then compare the steps with the PySpark reference.",
    "orders = [\n    {\"status\": \"complete\", \"amount\": 125},\n    {\"status\": \"pending\", \"amount\": 75},\n    {\"status\": \"complete\", \"amount\": 40},\n]\n# Filter completed orders and print their total amount\n",
    "orders = [{'status': 'complete', 'amount': 125}, {'status': 'pending', 'amount': 75}, {'status': 'complete', 'amount': 40}]\ncompleted = [order for order in orders if order['status'] == 'complete']\nprint(sum(order['amount'] for order in completed))",
    "Use a list comprehension to filter by status, then sum the selected amounts.",
    _quiz("What normally causes a lazy Spark DataFrame plan to execute?", ["An action such as show, count, or write", "Naming a DataFrame variable", "Importing a Python module"], 0, "Spark evaluates the plan when an action needs a result."),
    [_reading("PySpark DataFrame quickstart", "https://spark.apache.org/docs/latest/api/python/getting_started/quickstart_df.html", "Study schemas, DataFrame transformations, actions, and bounded results."), _reading("Author and execute notebooks in Microsoft Fabric", "https://learn.microsoft.com/en-us/fabric/data-engineering/author-execute-notebook", "See how PySpark code runs in a Fabric notebook.")],
    ["python-numpy-pandas", "sql-joins"],
    "How does a distributed DataFrame differ from a small in-memory Python list?",
    "Which operations should stay distributed rather than being returned to the driver?",
    ["Create and transform a schema-aware DataFrame", "Distinguish transformations from actions", "Avoid unbounded driver collection"],
    "165",
)

_add_custom_class(
    "pyspark-performance",
    "Python & PySpark",
    "Spark execution and performance",
    "Understand the execution costs behind Spark DataFrame operations and use plans and workload evidence before tuning.",
    [
        ("Distributed execution", "A driver plans work and coordinates executors over partitions. More executors do not remove skew, oversized partitions, or expensive data movement."),
        ("Shuffles and joins", "Grouping, sorting, and many joins can shuffle data across the cluster. Broadcast only a dimension known to be small enough for executor memory."),
        ("Measure before tuning", "Use explain to inspect the planned operations and Spark monitoring to inspect real stages. Cache only data reused enough to justify the memory cost."),
    ],
    "from pyspark.sql.functions import broadcast\n\norders = spark.read.table(\"silver_orders\")\nsmall_regions = spark.read.table(\"dim_region\")\njoined = orders.join(broadcast(small_regions), \"region_id\", \"left\")\njoined.explain(mode=\"formatted\")\njoined.show(5)",
    "python",
    "Group local order values by region to practice the aggregation intent before examining Spark's distributed plan.",
    "orders = [\n    {\"region\": \"North\", \"amount\": 125},\n    {\"region\": \"South\", \"amount\": 75},\n    {\"region\": \"North\", \"amount\": 40},\n]\n# Build a total amount per region\n",
    "orders = [{'region': 'North', 'amount': 125}, {'region': 'South', 'amount': 75}, {'region': 'North', 'amount': 40}]\ntotals = {}\nfor order in orders:\n    totals[order['region']] = totals.get(order['region'], 0) + order['amount']\nprint(totals)",
    "Accumulate each amount under its region key. The local exercise models the result, not Spark execution.",
    _quiz("Why is an unbounded DataFrame.collect() risky?", ["It can transfer the full result to driver memory", "It automatically partitions the data better", "It guarantees a broadcast join"], 0, "collect returns rows to the driver and can exhaust its memory when the result is large."),
    [_reading("Spark SQL performance tuning", "https://spark.apache.org/docs/latest/sql-performance-tuning.html", "Review shuffles, join strategies, adaptive execution, caching, and skew."), _reading("Fabric Spark compute", "https://learn.microsoft.com/en-us/fabric/data-engineering/spark-compute", "Connect Spark plans to Fabric compute and monitoring.")],
    ["pyspark-dataframes", "sql-aggregation"],
    "Which transformation in a query could cause a shuffle, and how would you verify it?",
    "What evidence would justify broadcasting or caching a dataset?",
    ["Recognize driver, executor, and partition responsibilities", "Identify common shuffle operations", "Tune from plans and measured workload behavior"],
    "{'North': 165, 'South': 75}",
)

_add_track_class(
    "etl-lifecycle",
    "ETL/ELT Fundamentals",
    "Ingestion patterns and data contracts",
    "integration",
    ["python-numpy-pandas", "sql-joins"],
    [_reading("What is ETL?", "https://learn.microsoft.com/en-us/power-query/power-query-what-is-power-query", "An approachable overview of repeatable data acquisition and transformation."), _reading("Introduction to Azure Data Factory", "https://learn.microsoft.com/en-us/azure/data-factory/introduction", "Connect ETL/ELT concepts to a managed orchestration service.")],
    "What needs to be true before a source extract is safe to load?",
    "What should a data contract say about schema changes and freshness?",
)

_add_custom_class(
    "etl-quality",
    "ETL/ELT Fundamentals",
    "Validate, reconcile, and quarantine",
    "Add observable quality gates so incomplete or invalid data is handled deliberately instead of silently published.",
    [
        ("Validation", "Check required fields, types, allowed values, freshness, and key uniqueness at pipeline boundaries."),
        ("Reconciliation", "Compare source and target row counts or totals, define acceptable tolerances, and retain failed rows with a reason."),
    ],
    "Read → validate required keys and ranges → write valid rows → quarantine invalid rows with run_id and reason",
    "python",
    "Separate invalid amounts from valid amounts and report both record counts.",
    "amounts = [120, -5, 45, None]\n# Count valid and invalid amounts\n",
    "amounts = [120, -5, 45, None]\nvalid = [value for value in amounts if isinstance(value, (int, float)) and value >= 0]\ninvalid = [value for value in amounts if not isinstance(value, (int, float)) or value < 0]\nprint({'valid': len(valid), 'invalid': len(invalid)})",
    "Use the same explicit type and range rule to build valid and invalid lists.",
    _quiz("What is the purpose of quarantining an invalid source row?", ["Preserve it with an actionable reason without publishing it as trusted data", "Hide the problem from pipeline monitoring", "Mark the whole source system as correct"], 0, "Quarantine keeps evidence available for triage and replay while protecting curated outputs."),
    [_reading("Power Query: What is Power Query?", "https://learn.microsoft.com/en-us/power-query/power-query-what-is-power-query", "See how repeatable transformations fit an ETL workflow."), _reading("Introduction to Azure Data Factory", "https://learn.microsoft.com/en-us/azure/data-factory/introduction", "Review data preview, validation, and orchestration capabilities.")],
    ["etl-lifecycle"],
    "How do you distinguish an expected late record from a corrupt one?",
    "Which source/target counts or totals should be reconciled for a financial report?",
    ["Write a boundary validation rule", "Compare source and target results", "Retain a reason and owner for failed records"],
    "{'valid': 2, 'invalid': 2}",
)

_add_track_class(
    "etl-incremental",
    "ETL/ELT Fundamentals",
    "Incremental loads, CDC, and idempotency",
    "integration",
    ["etl-quality"],
    [_reading("Introduction to Azure Data Factory", "https://learn.microsoft.com/en-us/azure/data-factory/introduction", "Review ingestion and orchestration patterns before designing incremental state."), _reading("Fabric Data Factory pipeline overview", "https://learn.microsoft.com/en-us/fabric/data-factory/pipeline-overview", "See how pipeline runs, parameters, triggers, and monitoring fit together.")],
    "How would a pipeline know which source changes were already committed?",
    "How do a watermark and a change feed differ in their failure and late-arrival behavior?",
)

_add_track_class(
    "etl-orchestration",
    "ETL/ELT Fundamentals",
    "Orchestration, observability, and replay",
    "integration",
    ["etl-incremental"],
    [_reading("Azure Data Factory: Pipelines and activities", "https://learn.microsoft.com/en-us/azure/data-factory/concepts-pipelines-activities", "Understand activity dependencies and success/failure control flow."), _reading("Fabric Data Factory pipeline overview", "https://learn.microsoft.com/en-us/fabric/data-factory/pipeline-overview", "Read about scheduling, parameters, run history, and monitoring.")],
    "What evidence would you need to safely replay a failed data load?",
    "Which errors should retry, and which should fail immediately for investigation?",
)

_add_track_class(
    "warehouse-grain",
    "Warehouse Design & Modeling",
    "Fact grain and business process modeling",
    "warehouse_modeling",
    ["etl-lifecycle", "sql-joins"],
    [_reading("Understand star schema and its importance for Power BI", "https://learn.microsoft.com/en-us/power-bi/guidance/star-schema", "Introduces grain, fact tables, and descriptive dimensions.")],
    "What exact business event does one row in this proposed fact table represent?",
    "What error appears if we join order-level facts directly to multiple order-item rows?",
)

_add_track_class(
    "warehouse-star-schema",
    "Warehouse Design & Modeling",
    "Dimensions, facts, and conformed models",
    "warehouse_modeling",
    ["warehouse-grain"],
    [_reading("Understand star schema and its importance for Power BI", "https://learn.microsoft.com/en-us/power-bi/guidance/star-schema", "Review fact and dimension roles and the benefits of a star-shaped model."), _reading("Model relationships in Power BI Desktop", "https://learn.microsoft.com/en-us/power-bi/transform-model/desktop-relationships-understand", "Connect relational keys to semantic-model filter propagation.")],
    "Which descriptive dimensions should filter a sales fact?",
    "How does a conformed Date or Customer dimension reduce conflicting definitions?",
)

_add_track_class(
    "warehouse-history-performance",
    "Warehouse Design & Modeling",
    "History, incremental processing, and performance",
    "warehouse_modeling",
    ["warehouse-star-schema", "etl-incremental"],
    [_reading("Understand star schema and its importance for Power BI", "https://learn.microsoft.com/en-us/power-bi/guidance/star-schema", "Read the sections on slowly changing dimensions and historical analysis.")],
    "Should an updated customer address rewrite last year's report?",
    "When is preserving a historical dimension version worth the added storage and processing?",
)

_add_track_class(
    "azure-sql-service-choices",
    "Azure SQL & T-SQL",
    "Select the right SQL platform",
    "azure_sql",
    ["sql-joins", "warehouse-grain"],
    [_reading("What is the Azure SQL Database service?", "https://learn.microsoft.com/en-us/azure/azure-sql/database/sql-database-paas-overview?view=azuresql", "Understand the managed Azure SQL Database service and operational responsibilities."), _reading("Migrate from SQL Server: overview", "https://learn.microsoft.com/en-us/data-migration/sql-server/overview", "Introduce discovery, assessment, business case, conversion, and migration."), _reading("Azure Private Link for Azure SQL Database", "https://learn.microsoft.com/en-us/azure/azure-sql/database/private-endpoint-overview?view=azuresql", "Review private endpoint approval and the separate public-network-access setting.")],
    "Which constraints matter most when moving this SQL Server workload?",
    "How do compatibility, control, availability, and operational effort change the target choice?",
)

_add_track_class(
    "azure-sql-tuning",
    "Azure SQL & T-SQL",
    "T-SQL transformations and query performance",
    "azure_sql",
    ["azure-sql-service-choices", "sql-cte-windows"],
    [_reading("Monitor and tune for performance", "https://learn.microsoft.com/en-us/sql/relational-databases/performance/monitor-and-tune-for-performance?view=sql-server-ver17", "Use observed plans, waits, and workload evidence rather than guesswork.")],
    "What evidence would distinguish a bad query plan from a slow upstream dependency?",
    "Which index change would you validate against both read performance and write cost?",
)

_add_track_class(
    "azure-sql-migration-recovery",
    "Azure SQL & T-SQL",
    "Migration, availability, and recovery",
    "azure_sql",
    ["azure-sql-tuning"],
    [_reading("Migrate from SQL Server: overview", "https://learn.microsoft.com/en-us/data-migration/sql-server/overview", "Review a staged migration workflow and target assessment."), _reading("What is the Azure SQL Database service?", "https://learn.microsoft.com/en-us/azure/azure-sql/database/sql-database-paas-overview?view=azuresql", "Understand managed backups and availability capabilities.")],
    "What must be validated before declaring a database cutover complete?",
    "How would you prove the recovery procedure meets the agreed RPO and RTO?",
)

_add_custom_class(
    "adf-pipeline-basics",
    "Azure & Fabric Data Factory",
    "Build a pipeline from activities",
    "Learn how orchestration, activity dependencies, triggers, and parameters organize a data movement workflow.",
    [
        ("Pipeline structure", "A pipeline groups activities into one repeatable workflow; dependencies control what runs after success, failure, or completion."),
        ("Service context", "Azure Data Factory supports hybrid data integration; Fabric Data Factory is the newer integrated experience for Fabric workloads. Choose based on current estate and workload."),
    ],
    "Copy source → validate result → transform → notify owner\nDependencies: success / failure / completion",
    "python",
    "Model a simple pipeline plan and print the activity sequence.",
    "activities = ['copy', 'validate', 'transform', 'notify']\n# Print the ordered sequence\n",
    "activities = ['copy', 'validate', 'transform', 'notify']\nprint(' -> '.join(activities))",
    "Join the ordered activity names with an arrow separator.",
    _quiz("What does a pipeline primarily provide?", ["A logical orchestration of dependent activities", "A replacement for data contracts", "A guarantee that all source data is accurate"], 0, "Pipelines coordinate activity execution; contracts, tests, and monitoring still matter."),
    [_reading("Introduction to Azure Data Factory", "https://learn.microsoft.com/en-us/azure/data-factory/introduction", "Overview of Azure Data Factory and hybrid ETL/ELT use cases."), _reading("Fabric Data Factory pipeline overview", "https://learn.microsoft.com/en-us/fabric/data-factory/pipeline-overview", "Modern Fabric pipeline activities, triggers, parameters, and monitoring.")],
    ["etl-lifecycle"],
    "Which activity should run only after source validation succeeds?",
    "When might a notebook be a better transform activity than a low-code dataflow?",
    ["Define pipeline activity order", "Use success/failure dependencies", "Distinguish Azure Data Factory from Fabric Data Factory"],
    "copy -> validate -> transform -> notify",
)

_add_custom_class(
    "adf-api-ingestion",
    "Azure & Fabric Data Factory",
    "Integrate APIs and semi-structured sources",
    "Plan an API ingestion that handles pagination, rate limits, credentials, changing schemas, and traceable raw landing.",
    [
        ("API contract", "Identify endpoint, authentication, pagination, rate limits, incremental parameters, response schema, and expected error codes."),
        ("Secure extraction", "Keep secrets in an approved store or use managed identity where supported; never log tokens or sensitive payload fields."),
    ],
    "Request page → validate status and schema → land raw response with request/run metadata\nContinue using the API's documented pagination token.",
    "python",
    "Combine two API pages of records and keep only the distinct ids in a stable order.",
    "pages = [[{'id': 2}, {'id': 1}], [{'id': 2}, {'id': 3}]]\n# Flatten pages and print sorted unique ids\n",
    "pages = [[{'id': 2}, {'id': 1}], [{'id': 2}, {'id': 3}]]\nids = {record['id'] for page in pages for record in page}\nprint(sorted(ids))",
    "Use a nested comprehension to read records from every page and a set to deduplicate identifiers.",
    _quiz("Where should an API credential be kept?", ["An approved secret store or managed identity", "A committed pipeline JSON file", "A plain-text run log"], 0, "Credentials should not be embedded in source or logs; use an approved identity or secret-management mechanism."),
    [_reading("Azure Data Factory: Introduction", "https://learn.microsoft.com/en-us/azure/data-factory/introduction", "Review connectors and integration options."), _reading("Python Tutorial: Data structures", "https://docs.python.org/3/tutorial/datastructures.html", "Refresh lists and dictionaries used to represent JSON-like records.")],
    ["adf-pipeline-basics", "python-csv-json"],
    "How could an API return all records without sending them in a single response?",
    "What should a pipeline log for troubleshooting without exposing personal data or credentials?",
    ["Plan pagination and rate-limit handling", "Validate semi-structured response shapes", "Protect credentials and sensitive payloads"],
    "[1, 2, 3]",
)

_add_custom_class(
    "adf-run-monitor-recovery",
    "Azure & Fabric Data Factory",
    "Schedule, monitor, and recover pipelines",
    "Turn a pipeline design into an operable service with a schedule, dependency handling, run history, retries, alerts, and a recovery path.",
    [
        ("Scheduling and control flow", "Use time or event triggers when appropriate; make dependencies, parameters, and environment settings explicit."),
        ("Operational recovery", "Capture run ids and counts, retry transient failures with bounded policies, and make replay safe through idempotent outputs."),
    ],
    "Trigger → run activities → record run_id/counts/status → alert on failure → replay safely after validation",
    "python",
    "Calculate a bounded retry delay total and report the failed activity count.",
    "retry_delays = [1, 2, 4]\nstatuses = ['success', 'failed', 'success']\n# Print total delay and failures\n",
    "retry_delays = [1, 2, 4]\nstatuses = ['success', 'failed', 'success']\nprint({'retry_delay_seconds': sum(retry_delays), 'failures': statuses.count('failed')})",
    "Sum the bounded delays and count the failed statuses.",
    _quiz("What makes a pipeline replay safe?", ["Idempotent writes and a known checkpoint/watermark", "Retrying forever with no run history", "Advancing progress before target writes"], 0, "Idempotent outputs and persisted checkpoints prevent duplication or skipped changes during replay."),
    [_reading("Azure Data Factory: Pipelines and activities", "https://learn.microsoft.com/en-us/azure/data-factory/concepts-pipelines-activities", "Review activity dependencies and failure paths."), _reading("Fabric Data Factory pipeline overview", "https://learn.microsoft.com/en-us/fabric/data-factory/pipeline-overview", "Read about schedules, event triggers, run history, and monitoring.")],
    ["adf-api-ingestion", "etl-incremental"],
    "What information would help the on-call engineer identify a failed activity?",
    "Which data checks should pass before a replayed pipeline is considered recovered?",
    ["Set an appropriate trigger", "Capture useful run telemetry", "Replay only after safe recovery checks"],
    "{'retry_delay_seconds': 7, 'failures': 1}",
)

_add_track_class(
    "operations-monitoring",
    "Platform Operations & DevOps",
    "Monitoring, SLAs, and runbooks",
    "operations_devops",
    ["adf-run-monitor-recovery"],
    [_reading("Monitor and tune for performance", "https://learn.microsoft.com/en-us/sql/relational-databases/performance/monitor-and-tune-for-performance?view=sql-server-ver17", "Connect operational metrics and trends to investigation.")],
    "What should users experience when a critical refresh misses its freshness target?",
    "Which signals show a platform incident versus one isolated pipeline defect?",
)

_add_track_class(
    "operations-git-security",
    "Platform Operations & DevOps",
    "Git, testing, identities, and CI/CD",
    "operations_devops",
    ["operations-monitoring"],
    [_reading("Overview of Fabric Git integration", "https://learn.microsoft.com/en-us/fabric/cicd/git-integration/intro-to-git-integration", "Learn version-control collaboration for Fabric items."), _reading("Overview of Fabric deployment pipelines", "https://learn.microsoft.com/en-us/fabric/cicd/deployment-pipelines/intro-to-deployment-pipelines", "Understand environment promotion and release controls."), _reading("Azure Private Link for Azure SQL Database", "https://learn.microsoft.com/en-us/azure/azure-sql/database/private-endpoint-overview?view=azuresql", "Review private endpoint, DNS, approval, and public-network-access considerations.")],
    "What evidence should exist before a production deployment is approved?",
    "How do managed identities and environment-specific configuration reduce release risk?",
)

_add_track_class(
    "fabric-foundations",
    "Microsoft Fabric",
    "Fabric experiences and OneLake",
    "fabric_platform",
    ["azure-sql-service-choices", "adf-pipeline-basics"],
    [_reading("What is Microsoft Fabric?", "https://learn.microsoft.com/en-us/fabric/fundamentals/microsoft-fabric-overview", "Map Fabric workloads to the end-to-end analytics platform."), _reading("OneLake, the unified data lake", "https://learn.microsoft.com/en-us/fabric/onelake/onelake-overview", "Understand tenant storage, workspace boundaries, discovery, and governance.")],
    "Would a SQL-first warehouse or an engineering lakehouse fit this workload better?",
    "How do OneLake and workspace boundaries affect ownership and data access?",
)

_add_custom_class(
    "fabric-notebooks-delta",
    "Microsoft Fabric",
    "Fabric notebooks, PySpark, and Delta tables",
    "Use Fabric notebooks to transform lakehouse data with PySpark and publish reliable Delta tables for downstream workloads.",
    [
        ("Notebook workflow", "Author code in notebook cells, use the attached lakehouse and Spark session, and monitor execution through notebook and Spark job details."),
        ("Lakehouse I/O and Delta", "Read and write lakehouse tables with Spark. Delta Lake adds transactional consistency and schema checks; choose append, overwrite, or keyed merge to match the load contract."),
        ("Orchestration and recovery", "Parameterize and orchestrate notebooks from pipelines, make retries safe, and retain run context. A full overwrite suits a deliberate rebuild; incremental processing needs a stable key and repeat-safe merge strategy."),
    ],
    "from pyspark.sql import functions as F\n\norders = spark.read.table(\"bronze_orders\")\nclean = orders.filter(F.col(\"order_id\").isNotNull())\n\n# Example full rebuild; incremental loads need a keyed merge strategy.\nclean.write.format(\"delta\").mode(\"overwrite\").saveAsTable(\"silver_orders\")",
    "python",
    "Validate required ids in a small local batch before comparing the check with the Fabric PySpark reference.",
    "orders = [\n    {\"order_id\": 101, \"amount\": 125},\n    {\"order_id\": None, \"amount\": 75},\n    {\"order_id\": 103, \"amount\": 40},\n]\n# Print the count of valid and invalid rows\n",
    "orders = [{'order_id': 101, 'amount': 125}, {'order_id': None, 'amount': 75}, {'order_id': 103, 'amount': 40}]\nvalid = [order for order in orders if order['order_id'] is not None]\ninvalid = [order for order in orders if order['order_id'] is None]\nprint({'valid': len(valid), 'invalid': len(invalid)})",
    "Use the same required-id rule for the valid and invalid lists. This local lab does not execute Spark.",
    _quiz("What does Delta Lake add to Fabric lakehouse tables?", ["Transactional consistency and integrity checks", "Automatic business definitions for every column", "A replacement for access controls"], 0, "Delta tables provide transactional consistency and integrity checks while working across Fabric workloads."),
    [_reading("Author and execute notebooks in Microsoft Fabric", "https://learn.microsoft.com/en-us/fabric/data-engineering/author-execute-notebook", "Review notebook cells, execution, monitoring, and parameterization."), _reading("Load data into a lakehouse with a notebook", "https://learn.microsoft.com/en-us/fabric/data-engineering/lakehouse-notebook-load-data", "Practice reading data and writing lakehouse tables with PySpark."), _reading("Lakehouse and Delta tables", "https://learn.microsoft.com/en-us/fabric/data-engineering/lakehouse-and-delta-tables", "Understand Delta table behavior, storage, and optimization.")],
    ["fabric-foundations", "pyspark-performance", "etl-incremental"],
    "How will a notebook run remain safe to retry after a partial failure?",
    "Which data should be preserved in Bronze, validated in Silver, and published for consumers?",
    ["Read and write Delta tables with PySpark", "Choose a load mode that matches the recovery contract", "Monitor and orchestrate notebook runs"],
    "{'valid': 2, 'invalid': 1}",
)

_add_track_class(
    "fabric-medallion",
    "Microsoft Fabric",
    "Lakehouse, Warehouse, and medallion layers",
    "fabric_platform",
    ["fabric-foundations", "fabric-notebooks-delta", "warehouse-star-schema"],
    [_reading("What is a lakehouse?", "https://learn.microsoft.com/en-us/fabric/data-engineering/lakehouse-overview", "Compare Lakehouse and Warehouse workload characteristics."), _reading("OneLake, the unified data lake", "https://learn.microsoft.com/en-us/fabric/onelake/onelake-overview", "Review OneLake storage and workspace concepts.")],
    "Which layer should preserve a source-aligned copy, and which should publish business-ready data?",
    "When does the lakehouse-to-warehouse path justify an additional data-serving layer?",
)

_add_track_class(
    "fabric-capacity-deployment",
    "Microsoft Fabric",
    "Workspaces, capacity, and deployment",
    "fabric_platform",
    ["fabric-medallion", "operations-git-security"],
    [_reading("Overview of Fabric deployment pipelines", "https://learn.microsoft.com/en-us/fabric/cicd/deployment-pipelines/intro-to-deployment-pipelines", "Review lifecycle stages, supported content, and environment promotion."), _reading("Overview of Fabric Git integration", "https://learn.microsoft.com/en-us/fabric/cicd/git-integration/intro-to-git-integration", "Understand source-control integration and workspace-level versioning.")],
    "How would you separate production workloads that have different owners or criticality?",
    "What telemetry and guardrails would you use before increasing shared capacity?",
)

_add_track_class(
    "powerbi-models",
    "Power BI",
    "Semantic models and dimensional relationships",
    "power_bi",
    ["fabric-medallion", "warehouse-star-schema"],
    [_reading("Model relationships in Power BI Desktop", "https://learn.microsoft.com/en-us/power-bi/transform-model/desktop-relationships-understand", "Understand how relationships propagate filters."), _reading("Understand star schema for Power BI", "https://learn.microsoft.com/en-us/power-bi/guidance/star-schema", "Review facts, dimensions, and semantic-model usability."), _reading("Direct Lake overview", "https://learn.microsoft.com/en-us/fabric/fundamentals/direct-lake-overview", "Compare Direct Lake with import and DirectQuery and review its behavior and constraints.")],
    "What should one row in the sales fact represent for this report?",
    "How can an ambiguous or many-to-many relationship distort a business measure?",
)

_add_track_class(
    "powerbi-dax-powerquery",
    "Power BI",
    "DAX measures and Power Query",
    "power_bi",
    ["powerbi-models", "python-numpy-pandas"],
    [_reading("DAX overview", "https://learn.microsoft.com/en-us/dax/dax-overview", "Introduce measures and their filter-context behavior."), _reading("What is Power Query?", "https://learn.microsoft.com/en-us/power-query/power-query-what-is-power-query", "See repeatable data connection and transformation steps.")],
    "Should this calculation happen while preparing a table or respond to report filters?",
    "Which transformation belongs upstream, and which is a reusable semantic calculation?",
)

_add_track_class(
    "powerbi-security-operations",
    "Power BI",
    "RLS/OLS, refresh, and governed releases",
    "power_bi",
    ["powerbi-dax-powerquery", "operations-git-security"],
    [_reading("Row-level security with Power BI", "https://learn.microsoft.com/en-us/fabric/security/service-admin-row-level-security", "Review role design and the limits of RLS for workspace roles."), _reading("Overview of Fabric deployment pipelines", "https://learn.microsoft.com/en-us/fabric/cicd/deployment-pipelines/intro-to-deployment-pipelines", "Study controlled development, test, and production promotion.")],
    "Which report audiences should see different rows or objects?",
    "How do workspace roles, report distribution, refresh ownership, and model security fit together?",
)

_add_track_class(
    "governance-ownership-lineage",
    "Data Governance & Quality",
    "Ownership, metadata, catalog, and lineage",
    "governance_quality",
    ["fabric-foundations", "powerbi-models"],
    [_reading("OneLake catalog overview", "https://learn.microsoft.com/en-us/fabric/governance/onelake-catalog-overview", "Review Fabric data discovery, governance status, and security management."), _reading("Microsoft Fabric lineage", "https://learn.microsoft.com/en-us/fabric/governance/lineage", "Follow upstream and downstream relationships between Fabric items.")],
    "Who should answer questions about the meaning and quality of a critical dataset?",
    "What minimum business and technical metadata makes a dataset safe to reuse?",
)

_add_custom_class(
    "governance-master-reference-data",
    "Data Governance & Quality",
    "Master and reference data management",
    "Apply stewardship, matching, quality rules, and explicit survivorship decisions to shared business entities and controlled value sets.",
    [
        ("Master versus reference data", "Master data describes shared business entities such as customers, products, or locations. Reference data provides controlled values such as country codes, currencies, or status categories."),
        ("Identity and stewardship", "Define entity keys, matching and deduplication rules, an accountable steward, and an authoritative source for each important attribute. Conflicts may require review rather than automatic merging."),
        ("Survivorship and lifecycle", "Document field-level survivorship, history, effective dates, and distribution rules. A golden record is a governed outcome with traceable decisions, not simply the newest source row."),
    ],
    "records = [\n    {\"master_id\": \"C-104\", \"source\": \"billing\", \"email\": \"billing@example.test\"},\n    {\"master_id\": \"C-104\", \"source\": \"crm\", \"email\": \"crm@example.test\"},\n]\nemail_priority = {\"billing\": 1, \"crm\": 2}\n\n# Example policy: CRM is authoritative for this synthetic email field.\nselected_email = max(records, key=lambda row: email_priority[row[\"source\"]])[\"email\"]\nprint(selected_email)",
    "python",
    "Apply an explicit source priority to one synthetic customer email conflict and print the selected value.",
    "records = [\n    {\"master_id\": \"C-104\", \"source\": \"billing\", \"email\": \"billing@example.test\"},\n    {\"master_id\": \"C-104\", \"source\": \"crm\", \"email\": \"crm@example.test\"},\n]\nemail_priority = {\"billing\": 1, \"crm\": 2}\n# Select the record from the higher-priority source\n",
    "records = [{'master_id': 'C-104', 'source': 'billing', 'email': 'billing@example.test'}, {'master_id': 'C-104', 'source': 'crm', 'email': 'crm@example.test'}]\nemail_priority = {'billing': 1, 'crm': 2}\nselected = max(records, key=lambda row: email_priority[row['source']])\nprint(selected['email'])",
    "Use max with a key function that looks up each row's source priority. This illustrates one explicit field rule, not a complete entity-resolution system.",
    _quiz("What makes a golden-record survivorship rule trustworthy?", ["It is explicit, stewarded, traceable, and appropriate to the field", "It always selects the most recently updated row", "It silently discards conflicting values"], 0, "Source authority and survivorship can differ by field and domain; decisions need owners and traceable rules."),
    [_reading("What is master data management?", "https://www.ibm.com/think/topics/master-data-management", "Review master and reference data domains, stewardship, reconciliation, and golden records."), _reading("OneLake catalog overview", "https://learn.microsoft.com/en-us/fabric/governance/onelake-catalog-overview", "Connect stewardship and discoverability to the Fabric data catalog.")],
    ["governance-ownership-lineage", "etl-quality"],
    "Which shared entities or controlled code lists cause disagreement across your source systems?",
    "Who should approve a survivorship rule when two systems provide conflicting values?",
    ["Distinguish master, reference, transactional, and metadata data", "Define explicit ownership and source authority", "Design traceable matching and survivorship rules"],
    "crm@example.test",
)

_add_track_class(
    "governance-quality-controls",
    "Data Governance & Quality",
    "Quality controls and issue ownership",
    "governance_quality",
    ["governance-ownership-lineage", "governance-master-reference-data", "etl-quality"],
    [_reading("OneLake catalog overview", "https://learn.microsoft.com/en-us/fabric/governance/onelake-catalog-overview", "Review governance insights, recommended actions, and security management in Fabric.")],
    "Which quality failures should stop a publish, and which should warn an owner?",
    "How should a business owner and engineering steward coordinate on a recurring quality issue?",
)

_add_track_class(
    "governance-privacy-lifecycle",
    "Data Governance & Quality",
    "Privacy, classification, access, and retention",
    "governance_quality",
    ["governance-quality-controls", "powerbi-security-operations"],
    [_reading("Apply sensitivity labels in Power BI", "https://learn.microsoft.com/en-us/fabric/enterprise/powerbi/service-security-sensitivity-label-overview", "Review classification and protection for Power BI content."), _reading("Row-level security with Power BI", "https://learn.microsoft.com/en-us/fabric/security/service-admin-row-level-security", "Understand row-filter security and validation.")],
    "Which fields are genuinely needed by this downstream report?",
    "What evidence should an auditor expect for access, retention, and a policy exception?",
)

_add_track_class(
    "operations-incidents",
    "Platform Operations & DevOps",
    "Incident response and continuous improvement",
    "operations_devops",
    ["operations-git-security", "governance-privacy-lifecycle"],
    [_reading("Monitor and tune for performance", "https://learn.microsoft.com/en-us/sql/relational-databases/performance/monitor-and-tune-for-performance?view=sql-server-ver17", "Use performance evidence for diagnosis and follow-up."), _reading("Overview of Fabric deployment pipelines", "https://learn.microsoft.com/en-us/fabric/cicd/deployment-pipelines/intro-to-deployment-pipelines", "Review release controls that can reduce deployment-related incidents.")],
    "What is the business impact and data correctness risk in this incident?",
    "What remediation would prevent recurrence without blaming an individual?",
)

_add_track_class(
    "architecture-requirements",
    "Architecture & Technical Leadership",
    "Translate business requirements into data architecture",
    "architecture_leadership",
    ["fabric-capacity-deployment", "powerbi-security-operations", "operations-incidents"],
    [_reading("What is Microsoft Fabric?", "https://learn.microsoft.com/en-us/fabric/fundamentals/microsoft-fabric-overview", "Review platform capabilities before comparing architecture options."), _reading("Migrate from SQL Server: overview", "https://learn.microsoft.com/en-us/data-migration/sql-server/overview", "Use discovery and assessment as examples of structured decision work.")],
    "What decision will the data product help a stakeholder make?",
    "How should freshness, security, availability, cost, and acceptance tests influence the design?",
)

_add_track_class(
    "architecture-capacity-tradeoffs",
    "Architecture & Technical Leadership",
    "Capacity, cost, and risk tradeoffs",
    "architecture_leadership",
    ["architecture-requirements"],
    [_reading("OneLake, the unified data lake", "https://learn.microsoft.com/en-us/fabric/onelake/onelake-overview", "Review workspace/capacity associations and ownership boundaries."), _reading("What is the Azure SQL Database service?", "https://learn.microsoft.com/en-us/azure/azure-sql/database/sql-database-paas-overview?view=azuresql", "Compare managed database options and service characteristics.")],
    "Which measured workload assumptions have the greatest effect on this capacity estimate?",
    "How would you present a lower-cost option and its reliability/performance tradeoffs?",
)

_add_track_class(
    "technical-leadership",
    "Architecture & Technical Leadership",
    "Technical leadership and stakeholder communication",
    "architecture_leadership",
    ["architecture-capacity-tradeoffs"],
    [_reading("Overview of Fabric Git integration", "https://learn.microsoft.com/en-us/fabric/cicd/git-integration/intro-to-git-integration", "Review collaboration and engineering governance patterns."), _reading("OneLake catalog overview", "https://learn.microsoft.com/en-us/fabric/governance/onelake-catalog-overview", "Connect leadership decisions with governance and accountability in Fabric.")],
    "What decision or risk does each stakeholder need to understand next?",
    "How can a technical lead communicate uncertainty and still recommend a practical next step?",
)
