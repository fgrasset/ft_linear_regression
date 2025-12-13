import matplotlib.pyplot as plt

class Plotter:
	def __init__(self, data):
		self.km = data['km']
		self.price = data['price']

	def plot_regression(self, theta0, theta1):
		try:
			plt.figure(figsize=(10, 6))
			plt.scatter(self.km, self.price, color='blue', label='Data points')

			# Calculate regression line points
			x_min = min(self.km)
			x_max = max(self.km)
			y_min = theta0 + theta1 * x_min
			y_max = theta0 + theta1 * x_max

			plt.plot([x_min, x_max], [y_min, y_max], color='red', label='Regression Line')
			plt.xlabel('Mileage (km)')
			plt.ylabel('Price')
			plt.title('Linear Regression: Price vs Mileage')
			plt.legend()
			plt.grid(True)
			plt.show()
		except Exception as e:
			print(f"Error plotting regression: {e}")
