# AI Recommendation System

# Dataset
items = [
  {
    "name": "Python  Programming",
    "category":["programming", "python", "coding", "technology"]
  },
  {
   "name": "Artificial Intelligence",
   "category":["ai", "machine learning", "python", "technology"]
  },
{
  "name": "Web Devlopment",
   "category":["html", "css", "javascript", "coding"]
},
{
  "name":"Data Science",
   "category": ["python", "data", "statistics","ai"]
 },
 {
   "name": "Graphic Design",
   "category":["design", "photoshop", "creativity"]
 },
 {
   "name":" Digital Marketing",
   "category": ["marketing", "business","seo"]
 }
 ]

print("===== AI Recommendation System =====")
print("Available interests:")
print("python, coding, ai machine learning, technology, html, css, javascript,")
print("data, statistics, design, photoshop, creativity, mareting, business, seo") 
 
user_input = input("\nEnter your interests (comma separated):").lower()

user_preferences = [x.strip()for x in user_input.split(",")]

recommendations = []

for item in items:
  score = len(set(user_preferences) & set (item["category"]))
if score > 0:
  recommendations.append((item["name"], score))

  recommendations.sort(key=lambda x: x[1], reverse=True)
print("\nRecommended Courses:\n")

if recommendations:
 for name, score in recommendations:
  print(f"{name}  Similarity Score: {score}")
else:
 print( "No recommendatione found.")  
