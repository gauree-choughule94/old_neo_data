dapibfed2e1af9e284625d690415f0bbafd0-2   # access token databricks
dapi33d4419952f9550ca330e08742a96f50-2

@concat(item().TABLE_SCHEMA,'_',item().TABLE_NAME,'csv')      # taken from below

## lookup query
SELECT TABLE_SCHEMA, TABLE_NAME
FROM INFORMATION_SCHEMA.TABLES
WHERE TABLE_TYPE = 'BASE TABLE';

SELECT * FROM @{pipeline().parameters.tablename}         => dynamic expression
<!-- below is output of lookup activity -->
{
	"count": 2,
	"value": [
		{
			"TABLE_SCHEMA": "dbo",
			"TABLE_NAME": "customers"
		},
		{
			"TABLE_SCHEMA": "dbo",
			"TABLE_NAME": "customers_copy"
		}
	],
	"effectiveIntegrationRuntime": "AutoResolveIntegrationRuntime (Central US)",
	"billingReference": {
		"activityType": "PipelineActivity",
		"billableDuration": [
			{
				"meterType": "AzureIR",
				"duration": 0.016666666666666666,
				"unit": "Hours"
			}
		],
		"totalBillableDuration": [
			{
				"meterType": "AzureIR",
				"duration": 0.016666666666666666,
				"unit": "Hours"
			}
		]
	},
	"durationInQueue": {
		"integrationRuntimeQueue": 0
	}
}

##### file stored in documents of this laptop