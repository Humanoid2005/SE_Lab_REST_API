# CSE 303P / Software Engineering Lab
# REST API Lab assignment

## Name: Sriram Srikanth
## Roll Number: IMT2023115

## API Reference for Simple Book Catalog API

#### Get all books

```http
  GET /api/books
```

![GET ALL REQUEST](/get_all.jpeg)

#### Get book

```http
  GET /api/book/${book_id}
```

| Parameter | Type     | Description                       |
| :-------- | :------- | :-------------------------------- |
| `book_id`      | `string` | **Required**. Id of book to fetch |


![GET REQUEST](/get.jpeg)

#### Add book

```http
  POST /api/book
```

| Parameter | Type     | Description                       |
| :-------- | :------- | :-------------------------------- |
| `book`      | `object` | **Required**. Book to add to Catalog |

```
{
  "id":<book_id>,
  "name":<book_name>,
  "author":<book_author>,
  "price":<book_price>
}
```

Send this in the request body

![POST REQUEST](/post.jpeg)

#### Delete book

```http
  DELETE /api/book/${book_id}
```

| Parameter | Type     | Description                       |
| :-------- | :------- | :-------------------------------- |
| `book_id`      | `string` | **Required**. Id of book to delete |

![DELETE REQUEST](/delete.jpeg)

## Run Locally

Clone the project

```bash
  git clone https://link-to-project
```

Go to the project directory

```bash
  cd SE_Lab_REST_API
```

Install dependencies

```bash
  pip install -r requirements.txt
```

Start the server

```bash
  py server.py
```






