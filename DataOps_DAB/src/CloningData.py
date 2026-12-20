# Databricks notebook source
# MAGIC %md
# MAGIC #### Cloning Data From PROD down the Environments
# MAGIC To start getting familiar with Databricks notebooks and git procedures, lets complete a very common task for Data Engineers - cloning data down the enviornments from production so that they can be used for analytical purposes like model creation, edited for feature engineering etc. All while safely leaving the production data untouched.
# MAGIC
# MAGIC De facto organizations will have a different strategies for this, as cloning of data into 3 different unity catalogues (and therefore storage locations) can bear some additional cost. Sometimes oragnizations might chose to just clone a sample of a dataset. But given we'll eventually be training a machine learning model off this data, we want to have as much data as possible for training & testing in the development unity catalogue.

# COMMAND ----------

# First read in the PROD Spotify Tracks table we just created to a spark dataframe
df = spark.table("prod_music.default.spotify_tracks_dataset")

# COMMAND ----------

# Next we want to write that data into the staging unity catalogue. Notice the delta merge command with mode as overwrite
df.write \
  .format("delta") \
  .mode("overwrite") \
  .option("mergeSchema", "true") \
  .saveAsTable("staging_music.default.spotify_tracks_dataset")

# COMMAND ----------

# Next we want to write that data into the dev unity catalogue.
df.write \
  .format("delta") \
  .mode("overwrite") \
  .option("mergeSchema", "true") \
  .saveAsTable("dev_music.default.spotify_tracks_dataset")

# COMMAND ----------

# MAGIC %md
# MAGIC Great! Now if you want, you can go visually confirm that the dataset exists in those staging & dev catalogues. 
# MAGIC
# MAGIC Do note that for simplicity here we have done an "overwrite" command between environments. In effect what this means is each time this notebook runs, as part of a scheduled pipeline, it will totally overwrite what is on staging & dev with what is on PROD. Sometimes this is actually the best thing to do for simplicities sake if the data is small and you're unconcerned about cost.
# MAGIC
# MAGIC However we would like to point out that sometimes the data is not small and cost is a big factor. You wouldn't want to completely overwrite a dataset that was a billion rows long - but each day only had an update of 1k rows. You'd be incurring a large extra cost with Databricks for no good reason. If that's your situation, you need the delta merge capability which we reference here: https://docs.delta.io/latest/delta-update.html