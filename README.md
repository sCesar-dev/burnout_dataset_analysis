# Burnout Dataset Analysis Report

![Dashboard](images/dashboard_image.png)
![Power BI](https://img.shields.io/badge/Power_BI-F2C811?style=for-the-badge&logo=powerbi&logoColor=black)
![Python](https://img.shields.io/badge/Python-3776AB?style=for-the-badge&logo=python&logoColor=white)
![SQL](https://img.shields.io/badge/SQL-CC2927?style=for-the-badge&logo=postgresql&logoColor=white)

## 📋 Project Description
A data analysis project focused on student mental health and burnout, utilizing a dataset of 150,000 records. This project covers the entire data engineering lifecycle, from extraction to visualization in interactive dashboards.

## 🏗️ Solution Architecture
Based on the *Data Engineering Lifecycle* (Reis & Housley, 2022), the project was divided into:
1. **Extraction:** Synthetic data collection via CSV.
2. **Validation & Cleaning:** Null value handling, ordinal column normalization, and type integrity checking (Python/Colab).
Validation script [here](src/etl_pipeline.py)
3. **Storage:** Relational modeling and batch ingestion.
4. **Visualization:** Interactive Power BI dashboard featuring course-specific analysis and infrastructure impact.

## 🔗 Access Links
- **Original Dataset:** [Kaggle](https://www.kaggle.com/datasets/sehaj1104/student-mental-health-and-burnout-dataset)
- **Cleaning Notebook (Part 1):** [Google Colab](https://colab.research.google.com/drive/1BICvNcR4nI_PgLB-BOejiVRb41UE3vIQ?usp=sharing)
- **Cleaning Notebook (Part 2):** [Google Colab](https://colab.research.google.com/drive/1HxEYtBwSo-f9v8f8p7sjFu5AUhlwJl_b?usp=sharing)
- **ETL Pipeline:** [src/etl_pipeline.py](src/etl_pipeline.py)
- **Data Analisys Report PT-BR:** [Data_Analisys_Report_PT-BR.md](Data_Analisys_Report_PT-BR.md)
- **Data Analisys Report EN:** [Data_Analisys_Report_EN.md](Data_Analisys_Report_EN.md)


## 🛠️ Technologies Used
- **Language:** Python
- **Libraries:** Pandas, SQLAlchemy
- **Database:** SQL Server / PostgreSQL (via Batch Pipeline)
- **BI Tool:** Microsoft Power BI

## 🐳 How to Run with Docker

This project includes a Docker environment to easily set up the PostgreSQL database.

1. Ensure you have [Docker](https://www.docker.com/get-started) and [Docker Compose](https://docs.docker.com/compose/install/) installed.
2. Clone this repository and open a terminal in the project's root directory.
3. Run the following command to start the database container in the background:
   ```bash
   docker-compose up -d
   ```
4. The PostgreSQL database will be accessible at `localhost:5432` with the following default credentials:
   - **User**: `admin`
   - **Password**: `adminpassword`
   - **Database**: `student_data`
5. The initialization script (`./db_setup/schema.sql`) will automatically run to set up the database schema upon container creation.
6. To stop the container, run:
   ```bash
   docker-compose down
   ```

## 📚 Reference
REIS, Joe; HOUSLEY, Matt. **Fundamentals of Data Engineering**: Plan and Build Robust Data Systems. 1st ed. Sebastopol: O'Reilly Media, 2022.