from elasticsearch import Elasticsearch
import csv

client = Elasticsearch(['http://localhost:9200'])
index_name = 'test'
if client.indices.exists(index=index_name):
    client.indices.delete(index=index_name)
client.indices.create(index=index_name)
with open('data.csv') as f:
    for row in csv.DictReader(f, skipinitialspace=True):
        row['offers_remote'] = True if row['offers_remote'] == 'true' else False
        if row['minimum_salary'] == '':
            del row['minimum_salary']
        if row['maximum_salary'] == '':
            del row['maximum_salary']
        row['hit_count'] = int(row['hit_count'])
        row['id'] = int(row['id'])
        client.index(index=index_name, document=row)
client.indices.refresh(index=index_name)
