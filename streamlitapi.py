import streamlit as st

def temperature_converter():
    st.subheader("Temperature Converter")
    option = st.radio("Select Conversion:", ["Celsius to Fahrenheit", "Fahrenheit to Celsius"])
    value = st.number_input("Enter Temperature:", format="%.2f")
    
    if option == "Celsius to Fahrenheit":
        result = (value * 9/5) + 32
        st.success(f"{value}°C is {result:.2f}°F")
    else:
        result = (value - 32) * 5/9
        st.success(f"{value}°F is {result:.2f}°C")

def length_converter():
    st.subheader("Length Converter")
    option = st.radio("Select Conversion:", ["Centimeters to Meters", "Meters to Centimeters"])
    value = st.number_input("Enter Length:", format="%.2f")
    
    if option == "Centimeters to Meters":
        result = value / 100
        st.success(f"{value} cm is {result:.2f} meters")
    else:
        result = value * 100
        st.success(f"{value} meters is {result:.2f} cm")

def weight_converter():
    st.subheader("Weight Converter")
    option = st.radio("Select Conversion:", ["Kilograms to Grams", "Grams to Kilograms"])
    value = st.number_input("Enter Weight:", format="%.2f")
    
    if option == "Kilograms to Grams":
        result = value * 1000
        st.success(f"{value} kg is {result:.2f} grams")
    else:
        result = value / 1000
        st.success(f"{value} grams is {result:.2f} kg")

def time_converter():
    st.subheader("Time Converter")
    option = st.radio("Select Conversion:", ["Days to Hours", "Hours to Days"])
    value = st.number_input("Enter Time:", format="%.2f")
    
    if option == "Days to Hours":
        result = value * 24
        st.success(f"{value} days is {result:.2f} hours")
    else:
        result = value / 24
        st.success(f"{value} hours is {result:.2f} days")

def main():
    st.title("Unit Converter")
    option = st.sidebar.selectbox("Choose Conversion Type:", ["Temperature", "Length", "Weight", "Time"])
    
    if option == "Temperature":
        temperature_converter()
    elif option == "Length":
        length_converter()
    elif option == "Weight":
        weight_converter()
    elif option == "Time":
        time_converter()

if __name__ == "__main__":
    main()
