# Databricks notebook source
# MAGIC %sql
# MAGIC SELECT * FROM `ia_poc_catalog`.`bronze`.`brnz_cybersec_endpoint_security_incidents`;

# COMMAND ----------

# MAGIC %sql
# MAGIC select id, tenant_id, count(*) from ia_poc_catalog.bronze.brnz_cybersec_endpoint_security_incidents
# MAGIC group by id, tenant_id
# MAGIC order by count(*) desc
# MAGIC limit 10
