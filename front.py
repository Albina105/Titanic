import streamlit as st
import requests

api_url = 'http://127.0.0.1:8000/predict'

st.title('Прогноз выживаемости')

p_class = st.number_input('Класс билета: ', value=0)
gender = st.selectbox('Пол: ', ['male', 'female'])
age = st.number_input('Возраст: ', value=0)
sib_sp = st.number_input('Кол-во братьев/сестёр/супругов: ', value=0)
parch = st.number_input('Кол-во родителей/детей: ', value=0)
fare = st.number_input('Цена билета: ', value=0)
embarked = st.selectbox('Порт посадки: ', ['C', 'Q', 'S'])

data = {
    "p_class": p_class,
    "gender": gender,
    "age": age,
    "sib_sp": sib_sp,
    "parch": parch,
    "fare": fare,
    "embarked": embarked
}

if st.button('Проверка'):
    try:
        answer = requests.post(api_url, json=data, timeout=10)
        if answer.status_code == 200:
            result = answer.json()
            st.success(f'Результат: {result.get("result")}')
        else:
            st.error(f'Ошибка: {answer.status_code}')
    except requests.exceptions.RequestException:
        st.error(f'Не удалось подключиться к API')