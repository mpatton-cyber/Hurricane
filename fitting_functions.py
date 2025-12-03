def linear (m, x, b):
    return m*x+b
def slope_units (x_unit, y_unit):
    x=x_unit.rstrip("s")
    y=y_unit.rstrip("s")
    print(x, "=x")
    return y + "/" + x
def print_equation (m, b, x_unit, y_unit):
    print("The equation of the line is: y = ", m, slope_units(x_unit, y_unit), "x +", b, y_unit)
    
def pascals (pressure):
    return pressure * 100
def velocity (knots):
    return round(knots/1.944, 3)
def storm_label(cat):
    if cat=="TS":
        return "TS"
    elif cat=="H1":
        return "H1"
    elif cat=="H2":
        return "H2"
    elif cat=="H3":
        return "H3"
    else:
        return "TD"
