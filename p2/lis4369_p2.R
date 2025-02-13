# Load the data from the URL
url <- "http://vincentarelbundock.github.io/Rdatasets/csv/datasets/mtcars.csv"
mtcars <- read.csv(url)

# 1) Display all data from file:
cat("1) Display all data from file:\n")
print(mtcars)

# 2) Display first 10 records:
cat("\n2) Display first 10 records:\n")
head(mtcars, 10)

# 3) Display last 10 records:
cat("\n3) Display last 10 records:\n")
tail(mtcars, 10)

# 4) Compactly display internal structure of R object (similar to info in Python):
cat("\n4) Compactly display internal structure of R object:\n")
str(mtcars)

# 5) Display column names:
cat("\n5) Display column names:\n")
colnames(mtcars)

# 6) Display first record/row with column names:
cat("\n6) Display first record/row with column names:\n")
head(mtcars, 1)

# 7) Display second column data (mpg), using column number:
cat("\n7) Display second column data (mpg), using column number:\n")
print(mtcars[, 2])

# 8) Display column data (cyl) using column name:
cat("\n8) Display column data (cyl) using column name:\n")
print(mtcars$cyl)

# 9) Display row/column data (3,4), that is, one field, using square bracket notation:
cat("\n9) Display row/column data (3,4) using square bracket notation:\n")
print(mtcars[3, 4])

# 10) Display all data for cars having greater than 4 cylinders:
cat("\n10) Display all data for cars having greater than 4 cylinders:\n")
print(mtcars[mtcars$cyl > 4, ])

# 11) Display all cars having more than 3 cylinders *and* greater than 4 gears:
cat("\n11) Display all cars having more than 3 cylinders *and* greater than 4 gears:\n")
print(mtcars[mtcars$cyl > 3 & mtcars$gear > 4, ])

# 12) Display all cars having more than 4 cylinders *and* exactly 4 gears:
cat("\n12) Display all cars having more than 4 cylinders *and* exactly 4 gears:\n")
print(mtcars[mtcars$cyl > 4 & mtcars$gear == 4, ])

# 13) Display all cars having more than 4 cylinders *or* exactly 4 gears:
cat("\n13) Display all cars having more than 4 cylinders *or* exactly 4 gears:\n")
print(mtcars[mtcars$cyl > 4 | mtcars$gear == 4, ])

# 14) Display all cars having more than 4 cylinders that do *not* have 4 gears:
cat("\n14) Display all cars having more than 4 cylinders that do *not* have 4 gears:\n")
print(mtcars[mtcars$cyl > 4 & mtcars$gear != 4, ])

# 15) Display total number of rows (only the number):
cat("\n15) Display total number of rows:\n")
print(nrow(mtcars))

# 16) Display total number of columns (only the number):
cat("\n16) Display total number of columns:\n")
print(ncol(mtcars))

# 17) Display total number of dimensions (i.e., rows and columns):
cat("\n17) Display total number of dimensions:\n")
print(length(dim(mtcars)))

# 18) Display column names:
cat("\n18) Display column names:\n")
print(colnames(mtcars))

# 19) Get mean, median, minimum, maximum, quantile, variance, and standard deviation of horsepower (Remove any missing values):
cat("\n19) Get mean, median, minimum, maximum, quantile, variance, and standard deviation of horsepower:\n")
hp_stats <- mtcars$hp
cat("Mean: ", mean(hp_stats, na.rm = TRUE), "\n")
cat("Median: ", median(hp_stats, na.rm = TRUE), "\n")
cat("Min: ", min(hp_stats, na.rm = TRUE), "\n")
cat("Max: ", max(hp_stats, na.rm = TRUE), "\n")
cat("Quantile: ", quantile(hp_stats, na.rm = TRUE), "\n")
cat("Variance: ", var(hp_stats, na.rm = TRUE), "\n")
cat("Standard Deviation: ", sd(hp_stats, na.rm = TRUE), "\n")

# 20) summary() function prints min, max, mean, median, and quantiles (also, number of NA's, if any):
cat("\n20) Summary of horsepower (hp):\n")
summary(mtcars$hp)

# 21) Create a plot using ggplot() (instead of qplot()):
cat("\n21) Create a plot using ggplot():\n")
library(ggplot2)

# Create a histogram for MPG with a customized title
ggplot(mtcars, aes(x = mpg)) +
  geom_histogram(binwidth = 1, fill = "skyblue", color = "black") +
  labs(title = "Hayden Therrell's MPG Distribution", x = "MPG", y = "Frequency") +
  theme_minimal()

# 22) Create a plot for any aspect of the data, use "Hayden Therrell" somewhere in the name, and use plot():
cat("\n22) Create a plot using plot():\n")
plot(mtcars$mpg, mtcars$hp, main = "Hayden Therrell's MPG vs Horsepower", xlab = "MPG", ylab = "Horsepower")
