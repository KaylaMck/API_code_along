import requests
import logging

# # response = requests.get('https://fakerapi.it/api/v2/users')

# query_params = {
#     "_quantity": '1'
# }

# response = requests.get('https://fakerapi.it/api/v2/users', params=query_params)

# response.raise_for_status()  # Ensure we got a successful response

# # print(response) 
# print(response.json())

def get_user(logger):

    url = 'https://fakerapi.it/api/v2/users'

    query_params = {
        "_quantity": '1'
    }

    try:
        response = requests.get(url, params=query_params)

        response.raise_for_status()  # Ensure we got a successful response
        
        return response.json()
        
    except Exception as e:
        logger.error(f"An error occurred: {e}")
        
    
def main(logger):

    user = get_user(logger)
    logger.info(f"Fetched user data: {user}")


if __name__ == "__main__":

    logging.basicConfig(
        level=logging.INFO,
        format="%(asctime)s - %(name)s - %(levelname)s - %(message)s",
        datefmt="%H:%M:%S"
    )
    logger = logging.getLogger()

    main(logger)
