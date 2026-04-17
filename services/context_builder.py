class ContextBuilder:

    def build(self, data):
        return f"""
You are a financial categorization system.

Transaction:
{data['description']}
Vendor:
{data.get('vendor')}

Industry:
{data['industry']}

Available Categories:
{data['categories']}

Historical Transactions:
{data['history']}

Return ONLY JSON:
{{
  "category": "",
  "confidence": 0.0,
  "reasoning": ""
}}
"""