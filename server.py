from flask import Flask, jsonify, request

app = Flask(__name__)

books = {}

@app.route("/api/book",methods=["POST"])
def addBook():
    new_book = request.get_json()
    
    if not request.is_json or new_book is None:
        return jsonify({
            "message": "Invalid message format"
        }),400
    
    if "id" not in new_book:
        return jsonify({
            "message": "Missing 'id' field in book data"
        }),400
        
    books[new_book["id"]] = new_book
    
    return jsonify({
        "message":"Book has been added",
        "book":new_book
    }),201
    
@app.route("/api/book/<string:book_id>",methods=["GET"])
def getBook(book_id):
    print(books)
    
    if(books.get(book_id,None)==None):
        return jsonify({"book":None}),404
    
    return jsonify({"book":books[book_id]}),200

@app.route("/api/books",methods=["GET"])
def getAllBooks():
    return jsonify({"books":books}),200

@app.route("/api/book/<string:book_id>",methods=["DELETE"])
def deleteBook(book_id):
    if(books.get(book_id,None)==None):
        return jsonify({"book":None}),404
    
    book = books[book_id]
    
    del books[book_id]
    
    return jsonify({
        "message":"Book deleted",
        "book":book
    }),200
    
if __name__ == '__main__':
    app.run(debug=True)