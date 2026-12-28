#!/usr/bin/env python3
import json
egg = json.load(open('categories/databases/clickhouse/clickhouse.json'))
script = egg['scripts']['installation']['script']

print("Full ClickHouse installation script:")
print(script[:2000])