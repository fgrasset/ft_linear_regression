import csv
import pandas as pd
from ft_linear_regression.utils.logger import setup_logging

class Preprocessing:
	def __init__(self, filename=None):
		self.logger = setup_logging()
		self.filename = filename

	def extract(self):
		data = {'km': [], 'price': []}
		try:
			with open(self.filename, newline='') as csvfile:
				reader = csv.DictReader(csvfile)
				for row in reader:
					if row['km'] and row['price']:
						data['km'].append(float(row['km']))
						data['price'].append(float(row['price']))
			return data
		except Exception as e:
			self.logger.error(f"Error reading file {self.filename}: {e}")
			return None
