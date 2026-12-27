<template>
  <div class="wrapper">
    <main>
      <form class="bg-white shadow rounded px-8 pt-6 pb-8 mb-4 iris-form">
        <div class="flex items-center justify-between border-b rounded-t mb-5">
          <h4 class="text-xl font-semibold text-blue-500">
            Классификация цветка Ириса
          </h4>
        </div>

        <div class="mb-5">
          <label for="petal_length" class="block mb-2 text-sm font-medium text-gray-900">Длина лепестка</label>
          <input type="text" id="petal_length" v-model="form.petal_length"
            class="bg-gray-50 border border-gray-300 text-gray-900 text-sm rounded-lg focus:ring-blue-500 focus:border-blue-500 block w-full p-2.5">
        </div>

        <div class="mb-5">
          <label for="petal_width" class="block mb-2 text-sm font-medium text-gray-900">Ширина лепестка</label>
          <input type="text" id="petal_width" v-model="form.petal_width"
            class="bg-gray-50 border border-gray-300 text-gray-900 text-sm rounded-lg focus:ring-blue-500 focus:border-blue-500 block w-full p-2.5">
        </div>

        <div class="mb-5">
          <label for="sepal_length" class="block mb-2 text-sm font-medium text-gray-900">Длина чашелистика</label>
          <input type="text" id="sepal_length" v-model="form.sepal_length"
            class="bg-gray-50 border border-gray-300 text-gray-900 text-sm rounded-lg focus:ring-blue-500 focus:border-blue-500 block w-full p-2.5">
        </div>

        <div class="mb-5">
          <label for="sepal_width" class="block mb-2 text-sm font-medium text-gray-900">Ширина чашелистика</label>
          <input type="text" id="sepal_width" v-model="form.sepal_width"
            class="bg-gray-50 border border-gray-300 text-gray-900 text-sm rounded-lg focus:ring-blue-500 focus:border-blue-500 block w-full p-2.5">
        </div>

        <div class="flex items-center justify-between">
          <button type="button" @click="predict()"
            class="w-full text-white bg-blue-700 hover:bg-blue-800 focus:ring-4 focus:outline-none focus:ring-blue-300 font-medium rounded-lg text-sm px-5 py-2.5 text-center">
            Узнать ответ
          </button>
        </div>
      </form>
    </main>
  </div>
</template>

<script>
import axios from 'axios'

export default {
  data() {
    return {
      form: {
        petal_length: 5.1,
        petal_width: 2.4,
        sepal_length: 5.8,
        sepal_width: 2.8,
      },
    }
  },
  methods: {
    async predict() {
      await axios
        .post('/api/predict/', this.form)
        .then(response => {
          console.log(response.data)
          alert(response.data)
        })
        .catch(error => {
          console.log('error', error)
        })
    },
  },
}
</script>

<style scoped>
.wrapper {
  min-height: 100vh;
  display: flex;
  flex-flow: column nowrap;
}
main {
  flex: 1 1 auto;
  display: flex;
  flex-flow: column nowrap;
  align-items: center;
  justify-content: center;
}
.iris-form {
  min-width: 440px;
}
</style>
