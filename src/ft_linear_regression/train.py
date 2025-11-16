import argparse
from ft_linear_regression.data.preprocessing import Preprocessing

LEARNING_RATE = 0.01
NB_ITERATION = 1000

class TrainLinear:

	def __init__(self, X_train=None):
		self.T0 = 0
		self.T1 = 0

		self.X_train = X_train

	def run(self):
		for iteration in range(NB_ITERATION):
			self.linear_descent()

	def linear_descent(self):
		sum_error_T0 = 0
		sum_error_T1 = 0

		for points in self.data_points:
			tmp_theta_0 =LEARNING_RATE

def parse_args():
	parser = argparse.ArgumentParser(description="Radar Data Processing")
	parser.add_argument('--file', type=str, help="The filepath to the training file", default=None)
	return parser.parse_args()

def main_training():
	args = parse_args()
	explore = Preprocessing(filename=args.file)
	X_train = explore.extract()
	print(X_train)
	train = TrainLinear()
	train.run()


if __name__== "__main__":
	main_training()
