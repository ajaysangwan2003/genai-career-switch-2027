from pydantic import BaseModel, Field

class SQLIntent(BaseModel):
    table_needed: str = Field(description="Primary database table to query")
    metrics: list[str] = Field(description="Columns or aggregations like SUM(revenue)")
    filters: list[str] = Field(default_factory=list, description="WHERE clause conditions")
    time_range: str | None = Field(default=None, description="Date filter if mentioned")

# Validating a dictionary (like JSON from an LLM):
raw_data = {
    "table_needed": "sales",
    "metrics": ["SUM(revenue)"],
    "filters": ["status = 'completed'"],
    "time_range": "last month"
}
intent = SQLIntent(**raw_data)  # ** unpacks the dict into keyword arguments
print(intent.table_needed)      # 'sales'
print(intent.model_dump_json(indent=2))