import argparse
from ft_linear_regression.data.preprocessing import Preprocessing

LEARNING_RATE = 0.01
NB_ITERATION = 1000

class TrainLinear:

	def __init__(self):
		self.theta0 = 0
		self.theta1 = 0

		self.data_points = None

	def run(self):
		i = 1

	def linear_descent(self):
		for points in self.data_points:
			tmp_theta_0 =LEARNING_RATE

def parse_args():
	parser = argparse.ArgumentParser(description="Radar Data Processing")
	parser.add_argument('--file', type=str, help="The filepath to the training file", default=None)
	return parser.parse_args()

def main_training():
	args = parse_args()
	explore = Preprocessing(filename=args.file)
	train_X = explore.extract()
	print(train_X)
	train = TrainLinear()
	train.run()


if __name__== "__main__":
	main_training()
