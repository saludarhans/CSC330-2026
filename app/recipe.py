import re, random

class recipe:
    def __init__(self, recipeID, authorID, name, description, tags, instructions, servings, prepTime, cookTime, status, date, rating):
        self.recipeID = int(recipeID)
          #In the Future, recipeID would be based on how many recipes are in the database + 1
        self.authorID = int(authorID)
        self.tags = list(tags)
        self.instructions = str(instructions)
        self.servings = int(servings)
        self.prepTime = int(prepTime)
        self.cookTime = int(cookTime)
        self.status = str(status)
        self.date = int(date)
        self.rating = int(rating)

        self.description = re.findall(r'\b\w+\b', str(description))
        self.name = re.findall(r'\b\w+\b', str(name))

    def __str__(self):
        return self.recipeID

    def __repr__(self):
        return str(self.recipeID)
    
        # Getter methods
    def get_authorID(self):
        return self.authorID

    def getName(self):
        return self.name

    def get_description(self):
        return print(self.description)

    def printDescription(self):
      print(" ".join(self.description))

    def getTags(self):
        return self.tags

    def get_instructions(self):
        return self.instructions

    def get_servings(self):
        return self.servings

    def get_prepTime(self):
        return self.prepTime

    def get_cookTime(self):
        return self.cookTime

    def getStatus(self):
        return self.status

    def get_date(self):
        return self.date

    def getRating(self):
        return self.rating
