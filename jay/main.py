from google.appengine.ext import webapp
from google.appengine.ext.webapp import util


class MainHandler(webapp.RequestHandler):
    def get(self):
        self.response.out.write("""
            <html>
            <body>
                <h2>Registration Form</h2>
                <form method="post">
                    Name: <input type="text" name="name"><br><br>
                    Email: <input type="text" name="email"><br><br>
                    Password: <input type="password" name="password"><br><br>
                    <input type="submit" value="Register">
                </form>
            </body>
            </html>
        """)

    def post(self):
        name = self.request.get("name")
        email = self.request.get("email")

        self.response.out.write(
            "<h3>Registration Successful!</h3>"
            "<p>Name: %s</p>"
            "<p>Email: %s</p>" % (name, email)
        )


def main():
    application = webapp.WSGIApplication(
        [('/', MainHandler)],
        debug=True
    )
    util.run_wsgi_app(application)


if __name__ == '__main__':
    main()