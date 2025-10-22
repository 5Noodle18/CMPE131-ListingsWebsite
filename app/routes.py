from flask import render_template, redirect, url_for
from app import myapp_obj
from datetime import date
from .forms import LoginForm
from .listings import Listings

@myapp_obj.route("/login", methods = ['POST'])
def login():
	form = LoginForm()
	if form.validate_on_submit():
		return redirect(url_for('showList'))
	return render_template("login.html", form = form)

@myapp_obj.route("/listings")
def showList():
	listing1 = Listings(
		image="images/cheapHouse.webp",
		title="Cheap House",
		description="This is a cheap house",
		price=50)
	listing2 = Listings(
                image="images/okHouse.png",
                title="Moderate House",
                description="This is an ok house",
                price=150)
	listing3 = Listings(
                image="images/greatHouse.jpg",
                title="Extravagant House",
                description="This is a fancy house",
                price=350)
	listings = [listing1, listing2, listing3]
	return render_template("listings.html", listings = listings)
