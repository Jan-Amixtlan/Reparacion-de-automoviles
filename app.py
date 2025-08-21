 #from flask import Flask, render_template

#app = Flask(__name__)

#@app.route("/")
#def home():
#    return render_template("index.html")

#if __name__ == "__main__":
 #   app.run(debug=True)


from flask import Flask, render_template

app = Flask(__name__)

# Ruta para la página principal
@app.route("/")
def home():
    """
    Renderiza el archivo index.html
    """
    return render_template("index.html")

# Ruta para la página "About Us"
@app.route("/about")
def about():
    """
    Renderiza el archivo page-about.html
    """
    return render_template("page-about.html")

# Ruta para la página "Services Grid"
@app.route("/services-grid")
def services_grid():
    """
    Renderiza el archivo page-services-grid.html
    """
    return render_template("page-services-grid.html")

# Ruta para la página "Services List"
@app.route("/services-list")
def services_list():
    """
    Renderiza el archivo page-services-list.html
    """
    return render_template("page-services-list.html")
    
# Ruta para la página "Services Single"
@app.route("/services-article")
def services_article():
    """
    Renderiza el archivo page-services-article.html
    """
    return render_template("page-services-article.html")

if __name__ == "__main__":
    app.run(debug=True)

