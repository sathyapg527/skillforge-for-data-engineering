"""Official Microsoft Learn visuals for selected cloud-platform classes."""

from __future__ import annotations

from typing import Any


SCREENSHOTS_BY_CLASS: dict[str, list[dict[str, str]]] = {
    "azure-sql-service-choices": [
        {
            "title": "Create an Azure SQL database",
            "image_url": "https://learn.microsoft.com/en-us/azure/azure-sql/database/media/single-database-create-quickstart/new-sql-database-basics.png",
            "alt": "Azure portal form showing the basic settings for a new Azure SQL database.",
            "caption": "Azure portal: database name, server, compute, and backup settings.",
            "source_url": "https://learn.microsoft.com/en-us/azure/azure-sql/database/single-database-create-quickstart?view=azuresql",
        },
        {
            "title": "Azure SQL private endpoint connections",
            "image_url": "https://learn.microsoft.com/en-us/azure/azure-sql/database/media/private-endpoint/pec-list-before.png",
            "alt": "Azure portal SQL server networking page listing private endpoint connections.",
            "caption": "Azure portal: review private endpoint connections and their approval state.",
            "source_url": "https://learn.microsoft.com/en-us/azure/azure-sql/database/private-endpoint-overview?view=azuresql",
        },
    ],
    "azure-sql-tuning": [
        {
            "title": "Azure SQL Query Performance Insight",
            "image_url": "https://learn.microsoft.com/en-us/azure/azure-sql/database/media/query-performance-insight-use/performance.png",
            "alt": "Azure portal Query Performance Insight dashboard with database performance charts.",
            "caption": "Azure portal: use Query Performance Insight to investigate query workload trends.",
            "source_url": "https://learn.microsoft.com/en-us/azure/azure-sql/database/query-performance-insight-use?view=azuresql",
        }
    ],
    "azure-sql-migration-recovery": [
        {
            "title": "Restore an Azure SQL database",
            "image_url": "https://learn.microsoft.com/en-us/azure/azure-sql/database/media/recovery-using-backups/restore-database-portal.png",
            "alt": "Azure portal SQL database overview with the Restore action highlighted.",
            "caption": "Azure portal: start a point-in-time database restore from the database overview.",
            "source_url": "https://learn.microsoft.com/en-us/azure/azure-sql/database/recovery-using-backups?view=azuresql",
        }
    ],
    "adf-pipeline-basics": [
        {
            "title": "Create an Azure Data Factory",
            "image_url": "https://learn.microsoft.com/en-us/azure/data-factory/media/quickstart-create-data-factory/data-factory-create-from-portal.png",
            "alt": "Azure portal Data Factory resource page with the Create action highlighted.",
            "caption": "Azure portal: create the Data Factory resource before authoring pipelines.",
            "source_url": "https://learn.microsoft.com/en-us/azure/data-factory/quickstart-create-data-factory",
        }
    ],
    "adf-api-ingestion": [
        {
            "title": "Azure Data Factory Copy Data tool",
            "image_url": "https://learn.microsoft.com/en-us/azure/data-factory/media/copy-data-tool/copy-data-tool.png",
            "alt": "Azure Data Factory Copy Data tool showing the guided data ingestion workflow.",
            "caption": "Azure Data Factory: configure source, destination, mappings, and scheduling.",
            "source_url": "https://learn.microsoft.com/en-us/azure/data-factory/copy-data-tool",
        }
    ],
    "adf-run-monitor-recovery": [
        {
            "title": "Monitor Azure Data Factory pipeline runs",
            "image_url": "https://learn.microsoft.com/en-us/azure/data-factory/media/monitor-visually/pipeline-runs.png",
            "alt": "Azure Data Factory Monitor page listing pipeline run status and run details.",
            "caption": "Azure Data Factory: inspect pipeline run status, duration, and errors.",
            "source_url": "https://learn.microsoft.com/en-us/azure/data-factory/monitor-visually",
        }
    ],
    "fabric-foundations": [
        {
            "title": "Create a Microsoft Fabric lakehouse",
            "image_url": "https://learn.microsoft.com/en-us/fabric/data-engineering/media/tutorial-build-lakehouse/new-lakehouse-name.png",
            "alt": "Microsoft Fabric New lakehouse dialog with the lakehouse name field.",
            "caption": "Microsoft Fabric: create a lakehouse inside a workspace.",
            "source_url": "https://learn.microsoft.com/en-us/fabric/data-engineering/tutorial-build-lakehouse",
        }
    ],
    "fabric-medallion": [
        {
            "title": "View a Delta table in a Fabric lakehouse",
            "image_url": "https://learn.microsoft.com/en-us/fabric/data-engineering/media/tutorial-build-lakehouse/lakehouse-delta-table.png",
            "alt": "Microsoft Fabric lakehouse explorer with a Delta table selected.",
            "caption": "Microsoft Fabric: inspect a lakehouse table before querying or serving it.",
            "source_url": "https://learn.microsoft.com/en-us/fabric/data-engineering/tutorial-build-lakehouse",
        }
    ],
    "pyspark-dataframes": [
        {
            "title": "PySpark code in a Fabric notebook",
            "image_url": "https://learn.microsoft.com/en-us/fabric/data-engineering/media/author-execute-notebook/language-command-in-cell.png",
            "alt": "Microsoft Fabric notebook cell configured to run PySpark code.",
            "caption": "Microsoft Fabric: author and execute PySpark transformations in a notebook cell.",
            "source_url": "https://learn.microsoft.com/en-us/fabric/data-engineering/author-execute-notebook",
        }
    ],
    "pyspark-performance": [
        {
            "title": "Monitor Spark job progress",
            "image_url": "https://learn.microsoft.com/en-us/fabric/data-engineering/media/author-execute-notebook/spark-progress-details.png",
            "alt": "Microsoft Fabric Spark job progress details showing execution stages and tasks.",
            "caption": "Microsoft Fabric: inspect Spark execution progress when validating a distributed workload.",
            "source_url": "https://learn.microsoft.com/en-us/fabric/data-engineering/author-execute-notebook",
        }
    ],
    "fabric-notebooks-delta": [
        {
            "title": "Load data into a Fabric lakehouse",
            "image_url": "https://learn.microsoft.com/en-us/fabric/data-engineering/media/lakehouse-notebook-explore/load-data-menu.png",
            "alt": "Microsoft Fabric lakehouse interface showing notebook-based data-loading options.",
            "caption": "Microsoft Fabric: use a notebook as one of the ways to load data into a lakehouse.",
            "source_url": "https://learn.microsoft.com/en-us/fabric/data-engineering/lakehouse-notebook-load-data",
        }
    ],
    "fabric-capacity-deployment": [
        {
            "title": "Fabric deployment pipeline stages",
            "image_url": "https://learn.microsoft.com/en-us/fabric/cicd/deployment-pipelines/media/intro-to-deployment-pipelines/full-pipeline-new.gif",
            "alt": "Animated Microsoft Fabric deployment pipeline with Development, Test, and Production stages.",
            "caption": "Microsoft Fabric: promote content through development, test, and production stages.",
            "source_url": "https://learn.microsoft.com/en-us/fabric/cicd/deployment-pipelines/intro-to-deployment-pipelines",
        }
    ],
    "powerbi-models": [
        {
            "title": "Power BI star-schema model",
            "image_url": "https://learn.microsoft.com/en-us/power-bi/transform-model/media/desktop-relationships-understand/model-diagram-star-schema.png",
            "alt": "Power BI Desktop model diagram with a Sales fact table related to four dimensions.",
            "caption": "Power BI Desktop: a star schema with a central fact table and descriptive dimensions.",
            "source_url": "https://learn.microsoft.com/en-us/power-bi/transform-model/desktop-relationships-understand",
        },
        {
            "title": "Power BI Direct Lake overview",
            "image_url": "https://learn.microsoft.com/en-us/fabric/fundamentals/media/direct-lake-overview/direct-lake-overview.svg",
            "alt": "Microsoft diagram showing a Direct Lake semantic model querying Delta tables in OneLake.",
            "caption": "Microsoft Learn: Direct Lake connects a semantic model to Delta tables stored in OneLake.",
            "source_url": "https://learn.microsoft.com/en-us/fabric/fundamentals/direct-lake-overview",
        },
    ],
    "powerbi-dax-powerquery": [
        {
            "title": "Power BI measures",
            "image_url": "https://learn.microsoft.com/en-us/power-bi/transform-model/media/desktop-measures/data-pane-measures.png",
            "alt": "Power BI Desktop Data pane with several measures highlighted.",
            "caption": "Power BI Desktop: measures are reusable calculations in the semantic model.",
            "source_url": "https://learn.microsoft.com/en-us/power-bi/transform-model/desktop-measures",
        },
        {
            "title": "Power Query transformations",
            "image_url": "https://learn.microsoft.com/en-us/power-query/media/power-query-what-is-power-query/power-query-transformations-list.png",
            "alt": "Power Query Editor showing transformation commands on the Home, Transform, and Add Column tabs.",
            "caption": "Power Query: apply repeatable shaping steps before data reaches its destination.",
            "source_url": "https://learn.microsoft.com/en-us/power-query/power-query-what-is-power-query",
        },
    ],
    "powerbi-security-operations": [
        {
            "title": "Assign Power BI row-level security members",
            "image_url": "https://learn.microsoft.com/en-us/fabric/security/media/service-admin-row-level-security/row-level-security-add-member.png",
            "alt": "Power BI service Row-level security page for adding users to a role.",
            "caption": "Power BI service: assign and validate users for a semantic-model security role.",
            "source_url": "https://learn.microsoft.com/en-us/fabric/security/service-admin-row-level-security",
        }
    ],
    "governance-ownership-lineage": [
        {
            "title": "Microsoft Fabric lineage view",
            "image_url": "https://learn.microsoft.com/en-us/fabric/governance/media/lineage/lineage-view.png",
            "alt": "Microsoft Fabric lineage view showing relationships between workspace items.",
            "caption": "Microsoft Fabric: trace upstream dependencies across items in a workspace.",
            "source_url": "https://learn.microsoft.com/en-us/fabric/governance/lineage",
        }
    ],
    "governance-master-reference-data": [
        {
            "title": "Explore data in the OneLake catalog",
            "image_url": "https://learn.microsoft.com/en-us/fabric/governance/media/onelake-catalog-overview/onelake-catalog-overview-general-view.png",
            "alt": "Microsoft Fabric OneLake catalog showing data items available to explore.",
            "caption": "Microsoft Fabric: catalog discovery supports governed publishing and reuse of shared data assets.",
            "source_url": "https://learn.microsoft.com/en-us/fabric/governance/onelake-catalog-overview",
        }
    ],
    "governance-quality-controls": [
        {
            "title": "Govern tab in the OneLake catalog",
            "image_url": "https://learn.microsoft.com/en-us/fabric/governance/media/onelake-catalog-overview/onelake-catalog-overview-govern.png",
            "alt": "Microsoft Fabric OneLake catalog Govern tab showing governance and tenant settings.",
            "caption": "Microsoft Fabric: review governance health and recommended actions in the OneLake catalog.",
            "source_url": "https://learn.microsoft.com/en-us/fabric/governance/onelake-catalog-overview",
        }
    ],
    "governance-privacy-lifecycle": [
        {
            "title": "Apply sensitivity labels in Power BI",
            "image_url": "https://learn.microsoft.com/en-us/fabric/enterprise/powerbi/media/service-security-sensitivity-label-overview/apply-label-protection.gif",
            "alt": "Animation showing a Power BI sensitivity label applied to content and retained when data is exported.",
            "caption": "Power BI: sensitivity labels classify content and can persist through supported export paths.",
            "source_url": "https://learn.microsoft.com/en-us/fabric/enterprise/powerbi/service-security-sensitivity-label-overview",
        }
    ],
    "operations-monitoring": [
        {
            "title": "Fabric capacity health",
            "image_url": "https://learn.microsoft.com/en-us/fabric/enterprise/media/metrics-app-preview-health-page/health-page-overview.png",
            "alt": "Microsoft Fabric Capacity Metrics app preview Health page with capacity status summaries and filters.",
            "caption": "Microsoft Fabric Capacity Metrics app preview: review health and throttling indicators.",
            "source_url": "https://learn.microsoft.com/en-us/fabric/enterprise/metrics-app-preview-health-page",
        }
    ],
    "operations-git-security": [
        {
            "title": "Git status for Fabric workspace items",
            "image_url": "https://learn.microsoft.com/en-us/fabric/cicd/git-integration/media/git-integration-process/git-status.png",
            "alt": "Microsoft Fabric workspace item list displaying Git synchronization status.",
            "caption": "Microsoft Fabric: identify synced, changed, and conflicting workspace items.",
            "source_url": "https://learn.microsoft.com/en-us/fabric/cicd/git-integration/git-integration-process",
        }
    ],
    "operations-incidents": [
        {
            "title": "Inspect an Azure Data Factory activity error",
            "image_url": "https://learn.microsoft.com/en-us/azure/data-factory/media/monitor-visually/activity-run-error.png",
            "alt": "Azure Data Factory activity run details with an error notification and diagnostic message.",
            "caption": "Azure Data Factory: inspect the failed activity details before planning a safe replay.",
            "source_url": "https://learn.microsoft.com/en-us/azure/data-factory/monitor-visually",
        }
    ],
}


def add_class_screenshots(classes: list[dict[str, Any]]) -> None:
    """Attach the verified screenshot metadata to each curriculum class."""
    for lesson in classes:
        lesson["screenshots"] = [
            dict(screenshot)
            for screenshot in SCREENSHOTS_BY_CLASS.get(lesson["id"], [])
        ]
