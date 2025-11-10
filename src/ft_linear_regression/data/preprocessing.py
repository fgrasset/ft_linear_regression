import csv
import pandas as pd
from ft_linear_regression.utils.logger import setup_logging

class Preprocessing:
	def __init__(self, filename=None):
		self.logger = setup_logging()
		self.filename = filename

	def extract(self) -> pd.DataFrame:
		with open(self.filename, newline='') as csvfile:
			reader = csv.DictReader(csvfile)
			train_X = pd.DataFrame(data=reader)
			return train_X
