import argparse
import csv
from ft_linear_regression.data.preprocessing import Preprocessing
from ft_linear_regression.utils.plot import Plotter

LEARNING_RATE = 0.1
NB_ITERATION = 1000

class TrainLinear:
	def __init__(self, data):
		self.km = data['km']
		self.price = data['price']
		self.m = len(self.km)
		self.theta0 = 0.0
		self.theta1 = 0.0
		self.cost_history = []

		# Normalization
		self.km_min = min(self.km)
		self.km_max = max(self.km)
		self.price_min = min(self.price)
		self.price_max = max(self.price)

		self.km_norm = [(x - self.km_min) / (self.km_max - self.km_min) for x in self.km]
		self.price_norm = [(y - self.price_min) / (self.price_max - self.price_min) for y in self.price]

	def train(self):
		print(f"Training on {self.m} data points...")
		for i in range(NB_ITERATION):
			self.gradient_descent()
			self.cost_history.append(self.calculate_cost())
			if i % 100 == 0:
				print(f"Iteration {i}: theta0={self.theta0:.4f}, theta1={self.theta1:.4f}, cost={self.cost_history[-1]:.6f}")

		self.denormalize()
		print("Training complete.")
		print(f"Final parameters: theta0={self.theta0}, theta1={self.theta1}")

	def gradient_descent(self):
		sum_error_t0 = 0
		sum_error_t1 = 0

		for i in range(self.m):
			prediction = self.estimate(self.km_norm[i])
			error = prediction - self.price_norm[i]
			sum_error_t0 += error
			sum_error_t1 += error * self.km_norm[i]

		self.theta0 -= LEARNING_RATE * (sum_error_t0 / self.m)
		self.theta1 -= LEARNING_RATE * (sum_error_t1 / self.m)

	def calculate_cost(self):
		total_error = 0
		for i in range(self.m):
			prediction = self.estimate(self.km_norm[i])
			error = prediction - self.price_norm[i]
			total_error += error ** 2
		return total_error / (2 * self.m)

	def estimate(self, km):
		return self.theta0 + self.theta1 * km

	def denormalize(self):
		delta_y = self.price_max - self.price_min
		delta_x = self.km_max - self.km_min

		# Transform normalized thetas to original scale
		real_theta1 = (delta_y / delta_x) * self.theta1
		real_theta0 = delta_y * self.theta0 - real_theta1 * self.km_min + self.price_min

		self.theta0 = real_theta0
		self.theta1 = real_theta1

	def save_model(self, filename="thetas.csv"):
		try:
			with open(filename, 'w') as f:
				f.write(f"{self.theta0},{self.theta1}")
			print(f"Model saved to {filename}")
		except IOError as e:
			print(f"Error saving model: {e}")

def parse_args():
	parser = argparse.ArgumentParser(description="Train Linear Regression Model")
	parser.add_argument('--file', type=str, help="Path to the training data CSV", default='data.csv')
	parser.add_argument('--plot', action='store_true', help="Plot the regression line and cost history")
	return parser.parse_args()

def main_training():
	args = parse_args()
	preprocessing = Preprocessing(filename=args.file)
	data = preprocessing.extract()

	if data:
		trainer = TrainLinear(data)
		trainer.train()
		trainer.save_model()

		if args.plot:
			plotter = Plotter(data)
			plotter.plot_regression(trainer.theta0, trainer.theta1)
	else:
		print("Failed to load data.")

if __name__== "__main__":
	main_training()
