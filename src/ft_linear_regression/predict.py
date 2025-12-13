import sys
import os

class Prediction:
	def __init__(self, model_file="thetas.csv"):
		self.theta0 = 0.0
		self.theta1 = 0.0
		self.load_model(model_file)

	def load_model(self, filename):
		if not os.path.exists(filename):
			print(f"Warning: {filename} not found. Using default parameters (0, 0).")
			return

		try:
			with open(filename, 'r') as f:
				content = f.read().strip()
				if content:
					t0, t1 = content.split(',')
					self.theta0 = float(t0)
					self.theta1 = float(t1)
		except Exception as e:
			print(f"Error loading model: {e}. Using default parameters.")

	def predict(self, mileage):
		return self.theta0 + (self.theta1 * mileage)

def get_mileage_input():
	while True:
		try:
			user_input = input("Enter a mileage (km): ")
			mileage = float(user_input)
			if mileage < 0:
				print("Mileage cannot be negative.")
				continue
			return mileage
		except ValueError:
			print("Invalid input. Please enter a number.")
		except (KeyboardInterrupt, EOFError):
			print("\nExiting.")
			sys.exit(0)

def main_predict():
	predictor = Prediction()
	mileage = get_mileage_input()
	price = predictor.predict(mileage)
	print(f"Estimated price: {price:.2f}")

if __name__ == "__main__":
	main_predict()
