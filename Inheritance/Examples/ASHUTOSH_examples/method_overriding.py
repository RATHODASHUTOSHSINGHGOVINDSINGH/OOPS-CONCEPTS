class ShippingCalculator:
    def calculate_cost(self, weight_kg):
        return weight_kg * 5.0  # Standard rate

class ExpressShippingCalculator(ShippingCalculator):
    def calculate_cost(self, weight_kg):
        # Overrides standard calculation with priority surcharge
        standard_rate = super().calculate_cost(weight_kg)
        return standard_rate + 15.0

# Demonstration
 
standard = ShippingCalculator()
express = ExpressShippingCalculator()

pkg_weight = 4.0
print(f"Standard Shipping Cost: ${standard.calculate_cost(pkg_weight)}")
print(f"Express Shipping Cost:  ${express.calculate_cost(pkg_weight)}")