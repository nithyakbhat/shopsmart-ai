1. Findings: question and Scope
This brief explains how data engineering can help ShopSmart manage its data and use it for AI applications. It covers the data engineering lifecycle, different types of storage, and a proposed architecture for handling customer details, orders, support chats and policy documents. It also explains how this data can be used by the customer churn model and demand forecasting model.

2. Findings: the Data Engineering Lifecycle
 It mainly includes the following stages.
 1. Sources
Data can come from different places, such as websites, mobile applications, databases, customer forms, files and business applications. For ShopSmart, the sources include customer details, order information, payment records, product details, and company policy documents.

2. Ingestion
Ingestion is the process of collecting data from different sources and bringing it into the system.
There are two common methods:
Batch processing: Data is collected and processed in groups at a fixed time. For example, ShopSmart can collect customer details and product updates every night.
Streaming: Data is collected and processed continuously as it arrives. For example, new orders and payments can be received in real time.

ETL and ELT are two methods used to move and prepare data.
ETL (Extract, Transform, Load): Data is collected from sources, cleaned and changed into the required format, and then stored in the destination.
ELT (Extract, Load, Transform): Data is first collected and stored in the destination. It is then cleaned and transformed when required.

3. Storage
After ingestion, data is stored in suitable databases or storage systems. Different types of storage are used depending on the data. For example, customer and order details can be stored in a relational database, while large files and documents can be stored in a data lake.

4. Transformation
Transformation means cleaning and preparing the data before using it. This includes removing duplicate records, handling missing values, correcting errors, changing data formats and combining information from different sources. The prepared data can then be used for training and prediction.

5. Serving
Serving means making the prepared data available to the applications and models that need it. For example, customer information can be given to the churn prediction model, past order details can be used by the demand forecasting model, and policy documents can be provided to the AI assistant to answer customer questions.

3. Findings: storage and Databases

| Storage type | What it is, in your own words | Typical real tools | When you would use it |
|---|---|---|---|
| Relational database | It stores data in tables with rows and columns. | PostgreSQL, MySQL | To store customer details, orders and payment information. |
| NoSQL database (Document database) | It stores data in flexible documents instead of fixed tables. | MongoDB, Amazon DynamoDB | To store product details, customer preferences and chat records. |
| Vector database | It stores numerical representations called embeddings and helps find information based on meaning. | Qdrant, Pinecone | To search policy documents and previous chats based on customer questions. |
| Data lake | It stores large amounts of raw data in different formats, such as text files, images and documents. | Amazon S3, Azure Data Lake Storage | To store raw customer data, chat records, logs and policy documents. |
| Data warehouse | It stores organised data mainly for reporting and analysis. | Google BigQuery, Amazon Redshift | To analyse sales, customer behaviour and business performance. |
| Lakehouse | It combines the features of a data lake and a data warehouse. | Databricks Lakehouse, Apache Iceberg | To store large datasets and use them for analytics and machine learning. |

4. Application to ShopSmart
Customer Records: Customer ID, name, email and contact details.
Live Order Data: Order ID, product, quantity, price and order time.
Payment Data: Transaction ID, amount and payment status.
Product Information: Product name, category, price and stock details.
Support Chats: Conversations between customers and the AI assistant.
Policy Documents: Return, refund and delivery rules.
Model Features and Predictions: Customer purchase history, churn predictions and future demand forecasts.
Embeddings: Numerical representations of policy documents and chats used by the AI assistant to find relevant information.

- Data ingestion
ShopSmart can use both batch and streaming methods.
Customer records, product details and policy documents can be collected using batch processing because they do not need to be updated every second.
Orders and payment details should use streaming because new transactions arrive continuously and need quick processing.
Support chats can be collected as they happen so that the assistant can respond quickly. Chat history can also be stored in batches for analysis.
Model predictions can be generated when required or at scheduled intervals, depending on the model.

- Data storage
Different storage systems can be used based on the type of data.
PostgreSQL: To store structured customer, order and payment details.
MongoDB: To store flexible product information and chat records.
Amazon S3: To store raw files, policy documents, logs and other large data.
Qdrant: To store embeddings created from policy documents and support chats.
Google BigQuery: To store organised data for sales analysis, customer behaviour analysis and reporting.

- Data transformation
After collecting the data, the system should clean and prepare it. Duplicate records should be removed, missing values should be handled and incorrect formats should be corrected. Order and customer details can be combined to create useful features for the churn model. Past sales and order information can be grouped by product and time to prepare data for demand forecasting.

- Data serving
The prepared data is then supplied to the required models and applications.
Customer churn model: Uses customer details, purchase history and order activity to identify customers who may stop using ShopSmart.
Demand forecasting model: Uses previous sales, order history and product information to predict future demand.
AI assistant: Uses the customer's question to search relevant policy documents and chat information through Qdrant. The retrieved information is then used to prepare an answer.

5. Recommendation
For ShopSmart, I recommend using a combination of relational databases, NoSQL databases, a data lake, a data warehouse and a vector database. Batch processing can be used for data that does not change frequently, while streaming can be used for orders and payments that need quick updates. This design can help ShopSmart manage large amounts of data and provide prepared information to its AI models and assistant.

Trade-offs considered:
Speed vs cost: Streaming provides faster updates, but it can cost more and needs more maintenance. Batch processing is simpler and can be more cost-effective.
Simplicity vs flexibility: Using only one database would make the system simpler, but different databases are better suited to different types of data.
Storage cost vs accessibility: A data lake can store large amounts of raw data at a lower cost, but additional processing is needed before it can be used easily.

I am least sure about using both MongoDB and PostgreSQL because some of their uses may overlap. The final choice would depend on the actual application requirements, team experience and maintenance cost.

6. Limitations
This architecture is only a proposed design and has not been implemented or tested with real ShopSmart data. The actual amount of data, team skills and system requirements are not known. The performance of the databases and models may also change when the number of customers and orders increases. Data privacy rules and the location where customer information can be stored must also be checked before implementation. Therefore, the final architecture may need changes based on real-world requirements.

7. References and AI-use Disclosure
References
- PostgreSQL, PostgreSQL Documentation, official documentation, date not specified, accessed 3 December 2026. https://www.postgresql.org/docs/  
- MongoDB, What is a Document Database?, official documentation, date not specified, accessed 3 December 2026. https://www.mongodb.com/resources/basics/databases/document-databases
- Qdrant, Qdrant Documentation - Vectors and Vector Search, official documentation, date not specified, accessed 3 December 2026. https://qdrant.tech/documentation/
- Amazon Web Services, Amazon S3 User Guide, official documentation, date not specified, accessed 3 December 2026. https://docs.aws.amazon.com/AmazonS3/latest/userguide/Welcome.html
- Google Cloud, BigQuery Documentation, official documentation, date not specified, accessed 3 December 2026. https://docs.cloud.google.com/bigquery/docs/
- Databricks, Batch vs. Streaming Data Processing, official documentation, date not specified, accessed 3 December 2026. https://docs.databricks.com/aws/en/data-engineering/batch-vs-streaming

AI-use Disclosure
I used ChatGPT to understand some data engineering concepts, organise the information and improve the structure of the brief. I reviewed the content and references and made changes to prepare the final answer in my own words.