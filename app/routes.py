from app import app
from flask import render_template, redirect, url_for
from app.forms import SearchForm
from app import cities
from app.recipe import recipe
import re

@app.route('/', methods= ['GET', 'POST'])
def search():
    form = SearchForm()
    searchQuery = None
    if form.valifate_on_submit():
        searchQuery = form.searchQuery.data
    OutputOrder = []
    firstPrioritizationList = []
    secondPrioritizationList = []
    
    for i in recipeList:
        if any(searchQuery.lower() in word.lower() for word in i.name):
            firstPrioritizationList.append(i)
        elif any(searchQuery.lower() in word.lower() for word in i.tags):
            firstPrioritizationList.append(i)
        elif any(searchQuery.lower() in word.lower() for word in i.description):
            secondPrioritizationList.append(i)
    
    firstPrioritizationList = sorted(firstPrioritizationList, key=lambda r: r.getRating(), reverse=True)
    secondPrioritizationList = sorted(secondPrioritizationList, key=lambda r: r.getRating(), reverse=True)
    
    finalOutput = firstPrioritizationList + secondPrioritizationList
    
    return render_template('search.html', form=form)

