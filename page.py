import streamlit as st
import requests

st.title('Предсказание стоимости машины')
brand=['Hyundai', 'Lexus', 'Chevrolet', 'Mercedes-Benz', 'Land Rover',
       'INFINITI', 'Chrysler', 'Mazda', 'GMC', 'Toyota', 'Cadillac',
       'Genesis', 'Ford', 'Buick', 'Jeep', 'Audi', 'Lincoln', 'BMW',
       'RAM', 'Kia', 'Lamborghini', 'Acura', 'Nissan', 'McLaren',
       'Porsche', 'Honda', 'Volkswagen', 'Pontiac', 'Dodge', 'Mitsubishi',
       'Volvo', 'FIAT', 'MINI', 'Jaguar', 'Aston Martin', 'Maserati',
       'Hummer', 'Bentley', 'Alfa Romeo', 'Plymouth', 'Ferrari', 'Scion',
       'Lotus', 'Suzuki', 'Rolls-Royce', 'Saab']
Ownership_history={'bad':0, 'Potentional Risk':1, 'Good':2}

with st.form("Введите характеристики автомобиля"):
    Brand=st.selectbox("марка", brand)
    Capacity=st.number_input('емкость двигателя')
    Valves=st.number_input("Клапаны")
    Accidents_or_damage=st.checkbox("Аварии или повреждения")
    one_owner_vehicle=st.checkbox('один владелец')
    Personal_use_only=st.checkbox("только для личного пользования")
    MPG_mean=st.number_input('расход(мили на галон)')
    Mileage=st.number_input('пробег')
    Usage_Intensity=st.number_input("интенсивность пользования")
    Ownership_History=st.selectbox("состояние автомобиля", Ownership_history.keys())
    Engine_Power=st.number_input('мощность двигателя')
    Fuel_Efficiency=st.number_input('эффективность топлива')
    Gallons_Per_Year=st.number_input("галонов топлива в год")
    car_year=st.number_input("возраст автомобиля")
    submit=st.form_submit_button("расчитать")

if submit:
    data={'Brand':Brand,'Capacity':Capacity,'Valves':Valves, 'Accidents_or_damage':Accidents_or_damage,
    'one_owner_vehicle':one_owner_vehicle, 'Personal_use_only':Personal_use_only, "MPG_mean":MPG_mean,
    'Mileage': Mileage, 'Usage_Intensity':Usage_Intensity,'Ownership_History':Ownership_history[Ownership_History],
    'Engine_Power':Engine_Power, 'Fuel_Efficiency':Fuel_Efficiency, 'Gallons_Per_Year':Gallons_Per_Year,
    'car_year':car_year
    }
    response = requests.post('http://127.0.0.1:8000/predict', json=data)
    st.write(response.json())