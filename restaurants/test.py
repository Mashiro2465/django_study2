from django.test import TestCase
from django.urls import reverse
from rest_framework import status
from rest_framework.test import APITestCase

from restaurants.models import Restaurant


class RestaurantModelTest(TestCase):
    def setUp(self):
    # Restaurant 모델 테스트 시 필요한 세팅 기재
        self.restaurant = {
            "name" : "Restaurant",
            "description" : "Restaurant description",
            "address" : "Restaurant address",
            "contact" : "Restaurant contact",
            "open_time": "10:00:00",
            "close_time": "22:00:00",
            "last_order": "21:00:00",
            "regular_holiday": "MON"
        }

    def test_create_restaurant(self):
# objects의 create 메서드를 테스트하기 위한 코드 기재
        restaurant = Restaurant.objects.create(**self.restaurant)


        self.assertEqual(Restaurant.objects.count(), 1)
        self.assertEqual(restaurant.name, self.restaurant['name'])
        self.assertEqual(restaurant.description, self.restaurant['description'])
        self.assertEqual(restaurant.address, self.restaurant['address'])
        self.assertEqual(restaurant.contact, self.restaurant['contact'])
        self.assertEqual(restaurant.open_time, self.restaurant['open_time'])
        self.assertEqual(restaurant.close_time, self.restaurant['close_time'])
        self.assertEqual(restaurant.last_order, self.restaurant['last_order'])
        self.assertEqual(restaurant.regular_holiday, self.restaurant['regular_holiday'])




class RestaurantViewTestCase(APITestCase):
    def setUp(self):
        # 테스트 코드를 작성하기 위해 필요한 것들을 미리 생성해두는 것
        self.restaurant = {
            "name" : "Restaurant",
            "description" : "Restaurant description",
            "address" : "Restaurant address",
            "contact" : "Restaurant contact",
            "open_time": "10:00:00",
            "close_time": "22:00:00",
            "last_order": "21:00:00",
            "regular_holiday": "MON"
        }


    def test_restaurant_list_view(self):
# url = reverse를 사용하고 url name은 'restaurant-list' 사용
		# get 메서드를 사용하여 restaurant list를 가져오는 것을 테스트하기 위한 코드를 작성
        url = reverse('restaurant_list')
        Restaurant.objects.create(**self.restaurant)

        response = self.client.get(url)

        self.assertEqual(response.status_code, status.HTTP_200_OK)
        self.assertEqual(len(response.data.get('results')), 1)
        self.assertEqual(response.data.get('results')[0].get('name'), self.restaurant['name'])
        self.assertEqual(response.data.get('results')[0].get('description'), self.restaurant['description'])
        self.assertEqual(response.data.get('results')[0].get('address'), self.restaurant['address'])
        self.assertEqual(response.data.get('results')[0].get('contact'), self.restaurant['contact'])
        self.assertEqual(response.data.get('results')[0].get('open_time'), self.restaurant['open_time'])
        self.assertEqual(response.data.get('results')[0].get('close_time'), self.restaurant['close_time'])
        self.assertEqual(response.data.get('results')[0].get('last_order'), self.restaurant['last_order'])
        self.assertEqual(response.data.get('results')[0].get('regular_holiday'), self.restaurant['regular_holiday'])

    def test_restaurant_post_view(self):
        # url = reverse를 사용하고 url name은 'restaurant-list' 사용
        # post 메서드를 사용하여 모델생성을 테스트 하기위한 코드를 작성
        url = reverse('restaurant_list')
        response = self.client.post(url, self.restaurant, format='json')

        self.assertEqual(response.status_code, 201)
        self.assertEqual(len(response.data.get('results')), 1)
        self.assertEqual(response.data.get('results')[0].get('name'), self.restaurant['name'])


    def test_restaurant_detail_view(self):
        # url = reverse를 사용하고 url name은 'restaurant-detail' 사용
	    # get 메서드를 사용하여 특정 restaurant 정보를 가져오는 것을 테스트 하기위한 코드를 작성
        restaurant = Restaurant.objects.create(**self.restaurant)
        url = reverse('restaurant-detail', kwargs={'pk': restaurant.id})
        response = self.client.get(url)

        self.assertEqual(response.status_code, 200)
        self.assertEqual(response.data.get('results')[0].get('name'), self.restaurant['name'])



    def test_restaurant_update_view(self):
# url = reverse를 사용하고 url name은 'restaurant-detail' 사용
				# post 메서드를 사용하여 restaurant 정보를 업데이트하는 것을 테스트 하기위한 코드를 작성

        restaurant = Restaurant.objects.create(**self.restaurant)
        url = reverse('restaurant-detail', kwargs={'pk': restaurant.id})

        update_restaurant_data = {
            "name" : "Updated restaurant",
            "description" : "Updated restaurant description",
            "address" : "Updated restaurant address",
            "contact" : "Updated restaurant contact",
            "open_time": "10:00:00",
            "close_time": "22:00:00",
            "last_order": "21:00:00",
            "regular_holiday": "MON"
        }

        response = self.client.put(url, update_restaurant_data, format='json')

        self.assertEqual(response.status_code, status.HTTP_200_OK)
        self.assertEqual(Restaurant.objects.count(), 1)
        self.assertEqual(response.data.get("name"), update_restaurant_data["name"])
        self.assertEqual(
            response.data.get("description"), update_restaurant_data["description"]
        )
        self.assertEqual(response.data.get("address"), update_restaurant_data["address"])
        self.assertEqual(response.data.get("contact"), update_restaurant_data["contact"])
        self.assertEqual(response.data.get("open_time"), update_restaurant_data["open_time"])
        self.assertEqual(response.data.get("close_time"), update_restaurant_data["close_time"])
        self.assertEqual(response.data.get("last_order"), update_restaurant_data["last_order"])
        self.assertEqual(response.data.get('regular_holiday'), update_restaurant_data['regular_holiday'])



def test_restaurant_delete_view(self):
# url = reverse를 사용하고 url name은 'restaurant-detail' 사용
				# post 메서드를 사용하여 모델삭제를 테스트하기 위한 코드를 작성
        restaurant = Restaurant.objects.create(**self.restaurant)
        url = reverse('restaurant-detail', kwargs={'pk': restaurant.id})

        response = self.client.delete(url)

        self.assertEqual(response.status_code, status.HTTP_204_NO_CONTENT)
        self.assertEqual(Restaurant.objects.count(), 0)