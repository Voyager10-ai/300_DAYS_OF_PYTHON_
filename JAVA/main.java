// public class learn {
//     public static void main(String[] args) {
//         System.out.println("Hello, World!");
//     }
// }

// public class learn{
//     public static void main(String[] args) {
//         System.out.println("*");
//         System.out.println("**");
//         System.out.println("***");
//         System.out.println("****");
//         System.out.println("*****");
//     }
// }

// public class learn{
//     public static void main(String[] args) {
//      // variables
//      String name = "John";
//         double price = 10.99;
//         int age = 21;
//         int a = 25;
//         int b = 10;

//     }
// }

// public class learn {
//     public static void main(String[] args){
//         // Variables
//         int a = 26;
//         int b = 10;
//         int sum = a + b;
//         //System.out.println(sum);
//         int diff = a - b;
//         //System.out.println(diff);
//         int mul = a * b;
//         //System.out.println(mul);
//         int div = a / b;
//         //System.out.println(div);
//         int mod = a % b;
//         // System.out.println(mod);  
//     }
// }

// import java.util.Scanner;

// public class learn {
//     public static void main(String[] args) {
//         Scanner sc = new Scanner(System.in);

//         int a = sc.nextInt();  // Reads first integer
//         int b = sc.nextInt();  // Reads second integer

//         int sum = a + b;
//         System.out.println(sum);
//     }
// }

// import java.util.*;

// public class learn {
//     public static void main(String[] args) {
//         Scanner sc = new Scanner(System.in);

//         int age = sc.nextInt();

//         if (age >= 18) {
//             System.out.println("Adult");
//         } else {
//             System.out.println("Not Adult");
//         }

//         sc.close();
//     }
// }

// import java.util.*;

// public class learn {
//     public static void main(String[] args) {
//         Scanner sc = new Scanner(System.in);

//         int x = sc.nextInt();

//         if (x % 2 == 0) {
//             System.out.println("even");
//         } else {
//             System.out.println("odd");
//         }
//     }
// }

// import java.util.*;

// public class learn {
//     public static void main(String[] args) {

//         Scanner sc = new Scanner(System.in);

//         int x = sc.nextInt();
//             if (x % 400==0) {
//                 System.out.println("leap");
//             } else {
//                 System.out.println("not leap yr");
//             }
//      }
// }

// import java.util.*;
// public class learn {
//     public static void main(String[] args ){
//         Scanner sc = new Scanner(System.in);
//         int x = sc.nextInt();
//         int i = 1;
//         for(i=1;i<=100;i++){
//             System.out.println(i);
//         }

//     }
// }

// import java util.*;
// public class learn {
//     public static void main(String[] args){
//         Scanner sc = new Scanner(System.in);
//         int sum =0;
//         int n = sc.nextInt();
//         for (int i=1;i<=n;i++ ){
//             sum = sum + i;
//         }
//         System.out.println("sum="+sum);
//     }
// }

// Multiplication Table using for loop
// import java.util.*;
// public class learn {
//     public static void main (String[]args){
//         Scanner sc = new Scanner(System.in);
//         int n = sc.nextInt();
//         for (int i = 1 ; i<=10; i++){
//             int multiply = n * i;
//             System.out.println(n + " x " + i + " = " + multiply);
//         }
//     }
// }

// Palindrome Number Check using while loop
// import java.util.*;
// public class learn {
//     public static void main (String[]args){
//         Scanner sc = new Scanner(System.in);
//         int n = sc.nextInt();
//         int og = n;
//         int rev = 0;
//         while(n > 0){
//             int digit = n % 10;
//             rev = rev * 10 + digit;
//             n = n / 10;
//         }
//         if (og == rev){
//             System.out.println("palindrome");
//         } else {
//             System.out.println("not palindrome");
//         }
//     }
// }

// Concatenate two HashMaps using putAll()
// class LearnConcatHashMaps {
//     public static void main(String[] args) {
//         Map<String, Integer> map1 = new HashMap<>();
//         map1.put("java", 95);
//         map1.put("python", 90);
//
//         Map<String, Integer> map2 = new HashMap<>();
//         map2.put("javascript", 85);
//         map2.put("python", 92);
//
//         Map<String, Integer> merged = new HashMap<>(map1);
//         merged.putAll(map2);
//         System.out.println("Merged: " + merged);
//     }
// }

// Concatenate Maps with conflict resolution using Map.merge
// class LearnMapMerge {
//     public static void main(String[] args) {
//         Map<String, Integer> scores1 = new HashMap<>();
//         scores1.put("math", 80);
//         scores1.put("science", 90);
//
//         Map<String, Integer> scores2 = new HashMap<>();
//         scores2.put("science", 95);
//         scores2.put("english", 88);
//
//         Map<String, Integer> merged = new HashMap<>(scores1);
//         scores2.forEach((key, val) -> merged.merge(key, val, Integer::sum));
//         System.out.println("Merged with sum: " + merged);
//     }
// }

// Switch statement
// class LearnSwitch {
//     public static void main(String[] args) {
//         int day = 3;
//         switch(day) { case 1: System.out.println("Mon"); break; default: System.out.println("Other"); }
//     }
// }

// For Loop
// class LearnFor {
//     public static void main(String[] args) {
//         for(int i=0; i<5; i++) System.out.println(i);
//     }
// }

// While Loop
// class LearnWhile {
//     public static void main(String[] args) {
//         int i=0;
//         while(i<5) { System.out.println(i); i++; }
//     }
// }

// Do While Loop
// class LearnDoWhile {
//     public static void main(String[] args) {
//         int i=0;
//         do { System.out.println(i); i++; } while(i<5);
//     }
// }

// Break Statement
// class LearnBreak {
//     public static void main(String[] args) {
//         for(int i=0; i<10; i++) { if(i==5) break; System.out.println(i); }
//     }
// }

// Continue Statement
// class LearnContinue {
//     public static void main(String[] args) {
//         for(int i=0; i<10; i++) { if(i%2==0) continue; System.out.println(i); }
//     }
// }

// Array Example
// class LearnArray {
//     public static void main(String[] args) {
//         int[] arr = {1, 2, 3, 4, 5};
//         for(int a : arr) System.out.println(a);
//     }
// }

// 2D Array Matrix Example
// class Learn2DArray {
//     public static void main(String[] args) {
//         int[][] matrix = {
//             {1, 2, 3},
//             {4, 5, 6},
//             {7, 8, 9}
//         };
//         for (int i = 0; i < matrix.length; i++) {
//             for (int j = 0; j < matrix[i].length; j++) {
//                 System.out.print(matrix[i][j] + " ");
//             }
//             System.out.println();
//         }
//     }
// }

// Methods and Overloading Example
// class LearnMethods {
//     public static int calculateSum(int a, int b) {
//         return a + b;
//     }
//     public static double calculateSum(double a, double b) {
//         return a + b;
//     }
//     public static void main(String[] args) {
//         System.out.println("Int sum: " + calculateSum(10, 20));
//         System.out.println("Double sum: " + calculateSum(5.5, 4.5));
//     }
// }

// Classes and Objects Example
// class Student {
//     String name;
//     int age;

//     public void printInfo() {
//         System.out.println("Name: " + this.name + ", Age: " + this.age);
//     }
// }
// class LearnClasses {
//     public static void main(String[] args) {
//         Student s1 = new Student();
//         s1.name = "Alice";
//         s1.age = 20;
//         s1.printInfo();
//     }
// }

// Constructor and 'this' Keyword Example
// class Car {
//     String brand;
//     int year;
//
//     // Parameterized Constructor
//     Car(String brand, int year) {
//         this.brand = brand;
//         this.year = year;
//     }
//
//     public void displayDetails() {
//         System.out.println("Brand: " + this.brand + ", Year: " + this.year);
//     }
// }
// class LearnConstructors {
//     public static void main(String[] args) {
//         Car car1 = new Car("Tesla", 2024);
//         car1.displayDetails();
//     }
// }

// Word Frequency Counter using HashMap
// class LearnWordCountHashMap {
//     public static void main(String[] args) {
//         String text = "java python java c++ python java";
//         String[] words = text.split(" ");
//         Map<String, Integer> freqMap = new HashMap<>();
//         for (String word : words) {
//             freqMap.put(word, freqMap.getOrDefault(word, 0) + 1);
//         }
//         System.out.println(freqMap);
//     }
// Word Frequency Counter using Java 8 Stream API & Collectors.groupingBy
// class LearnWordCountStreams {
//     public static void main(String[] args) {
//         String sentence = "apple banana apple orange banana apple";
//         Map<String, Long> counts = Arrays.stream(sentence.split(" "))
//             .collect(Collectors.groupingBy(Function.identity(), Collectors.counting()));
//         System.out.println(counts);
//     }
// Check if Key Exists using Map.containsKey and Map.getOrDefault
// class LearnCheckKeyExistMap {
//     public static void main(String[] args) {
//         Map<String, Integer> scores = new HashMap<>();
//         scores.put("Alice", 95);
//         scores.put("Bob", 88);
//
//         boolean hasAlice = scores.containsKey("Alice");
//         boolean hasCharlie = scores.containsKey("Charlie");
//
//         System.out.println("Alice exists: " + hasAlice);
//         System.out.println("Charlie exists: " + hasCharlie);
//         System.out.println("Charlie score: " + scores.getOrDefault("Charlie", 0));
//     }F
// Key Existence and Value Handling using Optional.ofNullable
// class LearnCheckKeyExistOptional {
//     public static void main(String[] args) {
//         Map<String, String> config = new HashMap<>();
//         config.put("db_host", "localhost");
//
//         Optional<String> host = Optional.ofNullable(config.get("db_host"));
//         Optional<String> port = Optional.ofNullable(config.get("db_port"));
//
//         System.out.println("Host: " + host.orElse("127.0.0.1"));
//         System.out.println("Port: " + port.orElse("5432"));
//     }
// }

// import java.util.*;
// public class function {
//     public static int calculateSum(int a , int b ){
//         int sum = a+b;
//         return sum;
//     }

//     public static void main (String args[]){
//         Scanner sc = new Scanner(System.in);
//         int a = sc.nextInt();
//         int b = sc.nextInt();
//         int sum = calculateSum(a,b);
//         System.out.println(sum);
//     }
// }

// import java.util.*;
// public class function{
//     public static int calculateProduct(int a , int b ){
//         int product = a*b;
//         return product;
//     }

//     public static void main(String args[]){
//         Scanner sc = new Scanner(System.in);
//         int a = sc.nextInt();
//         int b = sc.nextInt();
//         int product = calculateProduct(a,b);
//         System.out.println(product);
//     }
// }

// import java.util.*;
// public class start {
//     public static void calculateFactorial(int n) {
//         if (n<0){
//             System.out.println("invalid no");
//             return ;
//         }
//         int factorial = 1;
//         for (int i=n; i>=1 ; i--)
//         {
//             factorial = factorial * i;
//         }
//         System.out.println(factorial);
//     }
//     public static void main(String[] args) {
//         Scanner sc = new Scanner(System.in);
//         int n = sc.nextInt();
//         calculateFactorial(n);
//     }
// }

// import java.util.*;
// public class max {
//     public static int checkMaximum(int a , int b , int c) {  
//         int max = a; 
//         if (b>max){
//             max = b;
//         }
//         if (c>max){
//             max = c; 
//         }
//         return max;
//     }
//     public static void main(String[] args) {
//         Scanner sc = new Scanner(System.in);
//         int a = sc.nextInt();
//         int b = sc.nextInt();
//         int c = sc.nextInt();
//         int max = checkMaximum(a,b,c);
//         System.out.println("maximum no"+max);
//     }
// }

// import java.util.*;
// public class rev{
//     public static int revNo(int n) {
//         int rev = 0;
//         while (n>0) {
//             int lastdigit = n % 10;
//             rev = rev * 10 + lastdigit;
//             n = n/10;
//         }
//         return rev;
//     }
//     public static void main(String[] args) {
//         Scanner sc = new Scanner(System.in);
//         int n = sc.nextInt();
//         int result = revNo(n);
//         System.out.println("reverse = "+result);
//     }
// }

// import java.util.*;
// public class begineer{
//     public static int calculateGcd(int a , int b){
//         if (b==0){
//             return a ;
//         }
//         return calculateGcd(b, a%b);
//     }
//     public static void main(String[] args) {
//         Scanner sc = new Scanner(System.in);
//         int n = sc.nextInt();
//         int m = sc.nextInt();
//         int result = calculateGcd(n,m);
//         System.out.println("gcd = "+result);
//     }
// }

// Java Map Iteration Practice (Day 38)
// class MapIteration {
//     public static void main(String[] args) {
//         Map<String, Integer> map = new HashMap<>();
//         map.put("Alice", 85);
//         map.put("Bob", 92);
//         map.put("Charlie", 78);
//
//         // 1. Iterate over entrySet
//         for (Map.Entry<String, Integer> entry : map.entrySet()) {
//             System.out.println(entry.getKey() + " -> " + entry.getValue());
//         }
//
//         // 2. Iterate using forEach lambda (Java 8+)
//         map.forEach((k, v) -> System.out.println(k + ": " + v));
//     }
// }

// ARRAYS

// type[] arrayName = new type[size];   _____ syntax 
// type[] arrayName = {1,2,3,4,5,6};

// import java.util.*;
// public class array{
//     public static void main(String[] args) {
//         int marks[] = new int[3];
//         // int marks[] = {97,98,99};
//         // marks[0]=97;
//         // marks[1]=98;
//         // marks[2]=99;
//         System.out.println(marks[0]);
//         System.out.println(marks[1]);
//         System.out.println(marks[2]);

//         for (int i=0;i<3;i++){
//             System.out.println(marks[i]);
//         }
//     }
// }

// import java.util.*;
// public class arrays {
//     public static void main(String[] args) {
//         Scanner sc = new Scanner (System.in);
//             int size = sc.nextInt();
//             int numbers[] = new int[size];

//             //input
//             for (int i=0;i<size;i++){
//                 numbers[i] = sc.nextInt();
//             }

//             //output
//             for (int i=0;i<size;i++){
//                 System.out.println("enter value no "+i);

//             }
//         }
//     }

// -- Linear Search --

// import java.util.*;
// public class array1{
//         public static void main(String[] args) {
//             Scanner input = new Scanner(System.in);
//             int size = input.nextInt();

//             int numbers[] = new int[size];

//             for (int i =0; i<size ; i++){
//                 numbers[i] = input.nextInt();
//             }
//             int x = input.nextInt();

//             for(int i =0 ;i<numbers.length;i++){
//                 if(numbers[i] == x ){
//                     System.out.println("x founf at index"+i);
//                 }
//             }
//         }    
// }

// Take an array of names as input from the user and print them on the screen

// import java.util.*;

// public class array1 {
//     public static void main(String[] args) {
//         Scanner input = new Scanner(System.in);
//         System.out.println("how many friends are there : ");
//         int size = input.nextInt();

//         String names[] = new String[size];

//         for (int i = 0; i < size; i++) {
//             System.out.println("enter your friends name : ");
//             names[i] = input.next();
//         }
//         for (int i = 0; i < names.length; i++) {
//             System.out.println("my friends name is " + names[i]);
//         }

//     }
// }

// Find the max & min number in an array of integers 

// import java.util.*;

// public class Array2 {
//     public static void main(String[] args) {
//         Scanner input = new Scanner(System.in);
//         int size = input.nextInt();
//         int numbers[] = new int[size];

//         for (int i = 0; i < size; i++) {
//             numbers[i] = input.nextInt();
//         }
//         int max = Integer.MIN_VALUE;
//         int min = Integer.MAX_VALUE;

//         for (int i = 0; i < size; i++) {
//             if (numbers[i] > max) {
//                 max = numbers[i];
//             }
//             if (numbers[i] < min) {
//                 min = numbers[i];
//             }

//         }
//         System.out.println("max no is " + max);
//         System.out.println("min no is " + min);
//     }
// }

// 2D ARRAY

// type[]arrayName = new type[rows][columns];
// int[][] numbers = new int[3][4];


// import java.util.*;
// public class TwoDarrays{
//     public static void main(String[] args) 
//     {
//         Scanner sc = new Scanner(System.in);
//         int rows = sc.nextInt();
//         int columns = sc.nextInt();
//         int[][]numbers = new int[rows][columns];
//         // input
//         for (int i = 0 ; i<rows ; i++)
//         {
//             for(int j = 0 ; j<columns ; j++)
//             {
//                 numbers[i][j] = sc.nextInt();
//             }
//         }
//         // output
//         for (int i = 0 ; i<rows ; i++)
//         {
//             for(int j = 0 ; j<columns ; j++)
//                 {
//                 System.out.print(numbers[i][j]+" ");
//                 }
//             System.out.println();
//         }
//     }
// } 


// import java.util.*;
// public class question2D{
//     public static void main(String[] args) {
//         Scanner sc = new Scanner(System.in);

//         int rows = sc.nextInt();
//         int columns = sc.nextInt();

//         int[][] numbers = new int[rows][columns];

//         // input
//         for (int i = 0 ; i<rows ; i++){
//             for(int j = 0; j<columns ; j++){
//                 numbers[i][j] = sc.nextInt();
//             }
//             }

//             // no to search
//             int x = sc.nextInt();

//             // Search x 
//             for (int i = 0 ; i<rows ; i++){
//                 for(int j = 0 ; j<columns ; j++){
//                 if (numbers[i][j] == x){

//                     System.out.println("indices:"+i+" "+j);
//                 }
//             }
//             }
//         }
//     }

// Java File Size Practice (Day 42)
// import java.io.File;
// import java.nio.file.Files;
// import java.nio.file.Path;
// import java.nio.file.Paths;
// class FileSizePractice {
//     public static void main(String[] args) throws Exception {
//         File file = new File("README.md");
//         if (file.exists()) {
//             long bytesLegacy = file.length();
//             long bytesNio = Files.size(Paths.get("README.md"));
//             System.out.println("File size (File.length()): " + bytesLegacy + " bytes");
//             System.out.println("File size (Files.size()):  " + bytesNio + " bytes");
//         }
//     }
// }

// Java First N Lines Practice (Day 43)
// import java.io.BufferedReader;
// import java.io.FileReader;
// import java.nio.file.Files;
// import java.nio.file.Paths;
// import java.util.List;
// class FirstNLinesPractice {
//     public static void main(String[] args) throws Exception {
//         String filePath = "README.md";
//         int n = 5;
//         System.out.println("--- Reading First " + n + " Lines via Files.lines() ---");
//         try (var lines = Files.lines(Paths.get(filePath)).limit(n)) {
//             lines.forEach(System.out::println);
//         }
//     }
// }

// Java Longest Word in File Practice (Day 44)
// import java.nio.file.Files;
// import java.nio.file.Paths;
// import java.util.Arrays;
// import java.util.Comparator;
// class LongestWordFilePractice {
//     public static void main(String[] args) throws Exception {
//         String filePath = "README.md";
//         String longest = Files.lines(Paths.get(filePath))
//             .flatMap(line -> Arrays.stream(line.split("\\s+")))
//             .map(word -> word.replaceAll("^[^a-zA-Z0-9]+|[^a-zA-Z0-9]+$", ""))
//             .filter(w -> !w.isEmpty())
//             .max(Comparator.comparingInt(String::length))
//             .orElse("");
//         System.out.println("Longest word in " + filePath + ": " + longest + " (length: " + longest.length() + ")");
//     }
// }

// Java Random Line Practice (Day 45)
// import java.nio.file.Files;
// import java.nio.file.Paths;
// import java.util.List;
// import java.util.Random;
// class RandomLinePractice {
//     public static void main(String[] args) throws Exception {
//         String filePath = "README.md";
//         List<String> lines = Files.readAllLines(Paths.get(filePath));
//         if (!lines.isEmpty()) {
//             Random rand = new Random();
//             int index = rand.nextInt(lines.size());
//             System.out.println("Random line (" + (index + 1) + "/" + lines.size() + "): " + lines.get(index));
//         }
//     }
// }

// Java Check Parentheses Practice (Day 46)
// import java.util.Stack;
// class CheckParenthesesPractice {
//     public static boolean isValid(String s) {
//         Stack<Character> stack = new Stack<>();
//         for (char c : s.toCharArray()) {
//             if (c == '(') stack.push(')');
//             else if (c == '{') stack.push('}');
//             else if (c == '[') stack.push(']');
//             else if (c == ')' || c == '}' || c == ']') {
//                 if (stack.isEmpty() || stack.pop() != c) return false;
//             }
//         }
//         return stack.isEmpty();
//     }
//     public static void main(String[] args) {
//         String expr = "{[()]}";
//         System.out.println("Is '" + expr + "' valid? " + isValid(expr));
//     }
// }

// Java Circle Practice (Day 47)
// class CirclePractice {
//     private double radius;
//     public CirclePractice(double radius) {
//         if (radius < 0) throw new IllegalArgumentException("Radius cannot be negative");
//         this.radius = radius;
//     }
//     public double getArea() { return Math.PI * radius * radius; }
//     public double getPerimeter() { return 2 * Math.PI * radius; }
//     public static void main(String[] args) {
//         CirclePractice c = new CirclePractice(7.5);
//         System.out.println("Radius: " + c.radius + ", Area: " + c.getArea() + ", Perimeter: " + c.getPerimeter());
//     }
// }

// Java Convert to Int Practice (Day 48)
// class ConvertToIntPractice {
//     public static int customAtoi(String s) {
//         if (s == null) throw new IllegalArgumentException("Input string is null");
//         s = s.trim();
//         if (s.isEmpty()) throw new IllegalArgumentException("Input string is empty");
//         int sign = 1, idx = 0;
//         if (s.charAt(0) == '-') { sign = -1; idx++; }
//         else if (s.charAt(0) == '+') { idx++; }
//         long res = 0;
//         while (idx < s.length() && Character.isDigit(s.charAt(idx))) {
//             res = res * 10 + (s.charAt(idx) - '0');
//             if (sign * res > Integer.MAX_VALUE) return Integer.MAX_VALUE;
//             if (sign * res < Integer.MIN_VALUE) return Integer.MIN_VALUE;
//             idx++;
//         }
//         return (int) (sign * res);
//     }
//     public static void main(String[] args) {
//         String s = "  -42";
//         System.out.println("String: '" + s + "' -> int: " + customAtoi(s));
//     }
// }

// Java Convert to Roman Practice (Day 49)
// class ConvertToRomanPractice {
//     private static final int[] VALUES = {1000, 900, 500, 400, 100, 90, 50, 40, 10, 9, 5, 4, 1};
//     private static final String[] SYMBOLS = {"M", "CM", "D", "CD", "C", "XC", "L", "XL", "X", "IX", "V", "IV", "I"};
//     public static String intToRoman(int num) {
//         if (num < 1 || num > 3999) throw new IllegalArgumentException("Num must be between 1 and 3999");
//         StringBuilder sb = new StringBuilder();
//         for (int i = 0; i < VALUES.length; i++) {
//             while (num >= VALUES[i]) {
//                 num -= VALUES[i];
//                 sb.append(SYMBOLS[i]);
//             }
//         }
//         return sb.toString();
//     }
//     public static void main(String[] args) {
//         int year = 2026;
//         System.out.println("Year " + year + " in Roman Numerals: " + intToRoman(year));
//     }
// }

// Java Get and Print Practice (Day 50)
// import java.util.Scanner;
// class GetAndPrintPractice {
//     private String text;
//     public void getString(Scanner sc) {
//         System.out.print("Enter string: ");
//         this.text = sc.nextLine();
//     }
//     public void printString() {
//         if (this.text != null) {
//             System.out.println(this.text.toUpperCase());
//         }
//     }
//     public static void main(String[] args) {
//         GetAndPrintPractice obj = new GetAndPrintPractice();
//         // Scanner sc = new Scanner(System.in);
//         // obj.getString(sc);
//         // obj.printString();
//     }
// }

// Java Rectangle Practice (Day 51)
// class RectanglePractice {
//     private double length;
//     private double width;
//     public RectanglePractice(double length, double width) {
//         if (length < 0 || width < 0) throw new IllegalArgumentException("Dimensions cannot be negative");
//         this.length = length;
//         this.width = width;
//     }
//     public double getArea() { return length * width; }
//     public double getPerimeter() { return 2 * (length + width); }
//     public double getDiagonal() { return Math.hypot(length, width); }
//     public boolean isSquare() { return Math.abs(length - width) < 1e-7; }
//     public static void main(String[] args) {
//         RectanglePractice r = new RectanglePractice(12.0, 8.0);
//         System.out.println("Area: " + r.getArea() + ", Perimeter: " + r.getPerimeter() + ", IsSquare: " + r.isSquare());
//     }
// }

// Java Reverse Word Practice (Day 52)
// class ReverseWordPractice {
//     public static String reverseWordsOrder(String s) {
//         if (s == null || s.trim().isEmpty()) return s;
//         String[] words = s.trim().split("\\s+");
//         StringBuilder sb = new StringBuilder();
//         for (int i = words.length - 1; i >= 0; i--) {
//             sb.append(words[i]);
//             if (i > 0) sb.append(" ");
//         }
//         return sb.toString();
//     }
//     public static String reverseEachWord(String s) {
//         if (s == null) return null;
//         String[] words = s.split(" ");
//         StringBuilder sb = new StringBuilder();
//         for (int i = 0; i < words.length; i++) {
//             sb.append(new StringBuilder(words[i]).reverse().toString());
//             if (i < words.length - 1) sb.append(" ");
//         }
//         return sb.toString();
//     }
//     public static void main(String[] args) {
//         String input = "The quick brown fox";
//         System.out.println("Reversed Word Order: " + reverseWordsOrder(input));
//         System.out.println("Reversed Each Word : " + reverseEachWord(input));
//     }
// }

// Java Sum Zero Practice (Day 53)
// import java.util.*;
// class SumZeroPractice {
//     public static List<List<Integer>> threeSum(int[] nums) {
//         List<List<Integer>> res = new ArrayList<>();
//         if (nums == null || nums.length < 3) return res;
//         Arrays.sort(nums);
//         for (int i = 0; i < nums.length - 2; i++) {
//             if (i > 0 && nums[i] == nums[i - 1]) continue;
//             int left = i + 1, right = nums.length - 1;
//             while (left < right) {
//                 int sum = nums[i] + nums[left] + nums[right];
//                 if (sum == 0) {
//                     res.add(Arrays.asList(nums[i], nums[left], nums[right]));
//                     while (left < right && nums[left] == nums[left + 1]) left++;
//                     while (left < right && nums[right] == nums[right - 1]) right--;
//                     left++; right--;
//                 } else if (sum < 0) left++;
//                 else right--;
//             }
//         }
//         return res;
//     }
//     public static void main(String[] args) {
//         int[] arr = {-1, 0, 1, 2, -1, -4};
//         System.out.println("3Sum Triplets: " + threeSum(arr));
//     }
// }

// Java Binary to Decimal Practice (Day 54)
// class BinaryToDecimalPractice {
//     public static int binaryToDecimal(String binaryStr) {
//         if (binaryStr == null || binaryStr.isEmpty()) throw new IllegalArgumentException("Invalid binary string");
//         int decimal = 0;
//         int length = binaryStr.length();
//         for (int i = 0; i < length; i++) {
//             char c = binaryStr.charAt(i);
//             if (c != '0' && c != '1') throw new IllegalArgumentException("Non-binary char: " + c);
//             int bit = c - '0';
//             decimal += bit * Math.pow(2, length - 1 - i);
//         }
//         return decimal;
//     }
//     public static void main(String[] args) {
//         String b = "110101";
//         System.out.println("Binary: '" + b + "' -> Decimal: " + binaryToDecimal(b));
//     }
// }

// Java Flip a Coin Practice (Day 55)
// class FlipACoinPractice {
//     public static String flipCoin(double bias) {
//         return Math.random() < bias ? "Heads" : "Tails";
//     }
//     public static Map<String, Integer> flipBatch(int count, double bias) {
//         Map<String, Integer> counts = new HashMap<>();
//         counts.put("Heads", 0);
//         counts.put("Tails", 0);
//         for (int i = 0; i < count; i++) {
//             String res = flipCoin(bias);
//             counts.put(res, counts.get(res) + 1);
//         }
//         return counts;
//     }
//     public static void main(String[] args) {
//         System.out.println("Single Flip: " + flipCoin(0.5));
//         System.out.println("Batch 100 Flips: " + flipBatch(100, 0.5));
//     }
// }

// Java Random Number Practice (Day 56)
// class RandomNumberPractice {
//     public static int getRandomInt(int min, int max) {
//         return (int) (Math.random() * (max - min + 1)) + min;
//     }
//     public static double getRandomDouble(double min, double max) {
//         return min + (Math.random() * (max - min));
//     }
//     public static void main(String[] args) {
//         System.out.println("Random Int [1, 100]: " + getRandomInt(1, 100));
//         System.out.println("Random Double [0.0, 1.0]: " + getRandomDouble(0.0, 1.0));
//     }
// }

// Java Round Up Practice (Day 57)
// class RoundUpPractice {
//     public static int roundUpInt(double val) {
//         return (int) Math.ceil(val);
//     }
//     public static double roundUpToMultiple(double val, double multiple) {
//         return Math.ceil(val / multiple) * multiple;
//     }
//     public static void main(String[] args) {
//         System.out.println("Round Up (4.1): " + roundUpInt(4.1));
//         System.out.println("Round Up to Multiple (17, 5): " + roundUpToMultiple(17, 5));
//     }
// }

// class StandardDeviationPractice {
//     public static double calculateMean(double[] data) {
//         double sum = 0.0;
//         for (double x : data) sum += x;
//         return sum / data.length;
//     }
//     public static double calculateStdDev(double[] data, boolean isSample) {
//         double mean = calculateMean(data);
//         double sumSq = 0.0;
//         for (double x : data) sumSq += Math.pow(x - mean, 2);
//         double divisor = isSample ? (data.length - 1) : data.length;
//         return Math.sqrt(sumSq / divisor);
//     }
//     public static void main(String[] args) {
//         double[] arr = {10.0, 12.0, 23.0, 23.0, 16.0, 23.0, 21.0, 16.0};
//         System.out.println("Mean: " + calculateMean(arr));
//         System.out.println("Sample Std Dev: " + calculateStdDev(arr, true));
//         System.out.println("Population Std Dev: " + calculateStdDev(arr, false));
//     }
// }

// class DateTimeConvertPractice {
//     public static String formatISO(java.time.LocalDateTime dt) {
//         return dt.format(java.time.format.DateTimeFormatter.ISO_LOCAL_DATE_TIME);
//     }
//     public static long toEpochMilli(java.time.Instant instant) {
//         return instant.toEpochMilli();
//     }
//     public static void main(String[] args) {
//         java.time.LocalDateTime now = java.time.LocalDateTime.now();
//         System.out.println("ISO Format: " + formatISO(now));
//         System.out.println("Epoch Milli: " + toEpochMilli(java.time.Instant.now()));
//     }
// }

// class CurrentTimePractice {
//     public static String getCurrentTimeLocal() {
//         return java.time.LocalTime.now().format(java.time.format.DateTimeFormatter.ofPattern("HH:mm:ss"));
//     }
//     public static String getCurrentTimeUTC() {
//         return java.time.ZonedDateTime.now(java.time.ZoneOffset.UTC).format(java.time.format.DateTimeFormatter.ofPattern("yyyy-MM-dd HH:mm:ss z"));
//     }
//     public static void main(String[] args) {
//         System.out.println("Current Local Time: " + getCurrentTimeLocal());
//         System.out.println("Current UTC Time:   " + getCurrentTimeUTC());
//     }
// }

// class DateTimeFormatPractice {
//     public static String formatCustomPattern(java.time.LocalDateTime dt, String pattern) {
//         java.time.format.DateTimeFormatter formatter = java.time.format.DateTimeFormatter.ofPattern(pattern);
//         return dt.format(formatter);
//     }
//     public static void main(String[] args) {
//         java.time.LocalDateTime now = java.time.LocalDateTime.now();
//         System.out.println("Formatted Custom Pattern: " + formatCustomPattern(now, "yyyy-MM-dd HH:mm:ss.SSS"));
//     }
// }

// class MillisecondPractice {
//     public static long getEpochMillis() {
//         return System.currentTimeMillis();
//     }
//     public static long getDurationMillis(long startMillis) {
//         return System.currentTimeMillis() - startMillis;
//     }
//     public static void main(String[] args) {
//         long start = getEpochMillis();
//         try { Thread.sleep(15); } catch (InterruptedException e) {}
//         long elapsed = getDurationMillis(start);
//         System.out.println("Elapsed Milliseconds: " + elapsed + " ms");
//     }
// }

// Java Subtract Days Practice (Day 63)
// class SubtractDaysPractice {
//     public static java.time.LocalDate subtractDays(java.time.LocalDate date, long days) {
//         return date.minusDays(days);
//     }
//     public static java.time.LocalDateTime subtractDaysDateTime(java.time.LocalDateTime dt, long days) {
//         return dt.minusDays(days);
//     }
//     public static java.time.LocalDate subtractBusinessDays(java.time.LocalDate start, int businessDays) {
//         java.time.LocalDate current = start;
//         int remaining = businessDays;
//         while (remaining > 0) {
//             current = current.minusDays(1);
//             if (current.getDayOfWeek() != java.time.DayOfWeek.SATURDAY && current.getDayOfWeek() != java.time.DayOfWeek.SUNDAY) {
//                 remaining--;
//             }
//         }
//         return current;
//     }
//     public static void main(String[] args) {
//         java.time.LocalDate today = java.time.LocalDate.now();
//         System.out.println("Today: " + today);
//         System.out.println("10 Days Ago: " + subtractDays(today, 10));
//         System.out.println("5 Business Days Ago: " + subtractBusinessDays(today, 5));
//     }
// }

// Java All Words Contain 5 Characters Practice (Day 64)
// class FiveLetterWordsPractice {
//     public static boolean allWordsContain5Chars(String[] words) {
//         if (words == null || words.length == 0) return false;
//         for (String w : words) {
//             if (w == null || w.trim().replaceAll("^\\W+|\\W+$", "").length() != 5) {
//                 return false;
//             }
//         }
//         return true;
//     }
//     public static java.util.List<String> filter5LetterWords(String sentence) {
//         java.util.List<String> result = new java.util.ArrayList<>();
//         if (sentence == null) return result;
//         String[] words = sentence.split("\\s+");
//         for (String w : words) {
//             String clean = w.replaceAll("^\\W+|\\W+$", "");
//             if (clean.length() == 5) {
//                 result.add(clean);
//             }
//         }
//         return result;
//     }
//     public static void main(String[] args) {
//         String[] sample1 = {"apple", "grape", "peach", "lemon"};
//         System.out.println("All 5 chars: " + allWordsContain5Chars(sample1));
//         String text = "The quick brown fox jumps over the lazy dog";
//         System.out.println("Filtered 5-letter words: " + filter5LetterWords(text));
//     }
// }

import java.util.*;
























// Java Check String Practice (Day 65)
// class CheckStringPractice {
//     public static boolean isAlphanumeric(String s) {
//         if (s == null || s.isEmpty()) return false;
//         return s.matches("^[a-zA-Z0-9]+$");
//     }
//     public static boolean isNumeric(String s) {
//         if (s == null || s.isEmpty()) return false;
//         return s.matches("^-?\\d+(\\.\\d+)?$");
//     }
//     public static boolean isValidIPv4(String s) {
//         if (s == null) return false;
//         String[] parts = s.split("\\.");
//         if (parts.length != 4) return false;
//         for (String p : parts) {
//             try {
//                 int val = Integer.parseInt(p);
//                 if (val < 0 || val > 255) return false;
//                 if (p.length() > 1 && p.startsWith("0")) return false;
//             } catch (NumberFormatException e) {
//                 return false;
//             }
//         }
//         return true;
//     }
//     public static void main(String[] args) {
//         System.out.println("Is Alphanumeric: " + isAlphanumeric("Java2026"));
//         System.out.println("Is Numeric: " + isNumeric("-123.45"));
//         System.out.println("Is Valid IPv4: " + isValidIPv4("192.168.1.1"));
//     }
// }

// Java Find Substring & KMP Practice (Day 66)
// class FindSubstringPractice {
//     public static int findSubstringIndex(String text, String sub) {
//         if (text == null || sub == null) return -1;
//         return text.indexOf(sub);
//     }
//     public static java.util.List<Integer> kmpSearch(String text, String pattern) {
//         java.util.List<Integer> matches = new java.util.ArrayList<>();
//         if (text == null || pattern == null || pattern.isEmpty()) return matches;
//         int n = text.length(), m = pattern.length();
//         int[] lps = new int[m];
//         for (int i = 1, len = 0; i < m; ) {
//             if (pattern.charAt(i) == pattern.charAt(len)) {
//                 lps[i++] = ++len;
//             } else if (len != 0) {
//                 len = lps[len - 1];
//             } else {
//                 lps[i++] = 0;
//             }
//         }
//         for (int i = 0, j = 0; i < n; ) {
//             if (pattern.charAt(j) == text.charAt(i)) { i++; j++; }
//             if (j == m) { matches.add(i - j); j = lps[j - 1]; }
//             else if (i < n && pattern.charAt(j) != text.charAt(i)) {
//                 if (j != 0) j = lps[j - 1]; else i++;
//             }
//         }
//         return matches;
//     }
//     public static void main(String[] args) {
//         String text = "AABAACAADAABAABA", pattern = "AABA";
//         System.out.println("Index of 'AABA': " + findSubstringIndex(text, pattern));
//         System.out.println("KMP Matches: " + kmpSearch(text, pattern));
//     }
// }

// Java Find URL & Parser Practice (Day 67)
// class FindURLPractice {
//     public static java.util.List<String> extractURLs(String text) {
//         java.util.List<String> urls = new java.util.ArrayList<>();
//         if (text == null) return urls;
//         java.util.regex.Pattern p = java.util.regex.Pattern.compile("https?://[\\w\\.\\-]+(:\\d+)?(/[^\\s]*)?");
//         java.util.regex.Matcher m = p.matcher(text);
//         while (m.find()) {
//             urls.add(m.group());
//         }
//         return urls;
//     }
//     public static boolean isValidURL(String url) {
//         if (url == null) return false;
//         try {
//             new java.net.URL(url).toURI();
//             return true;
//         } catch (Exception e) {
//             return false;
//         }
//     }
//     public static void main(String[] args) {
//         String paragraph = "Check https://github.com and http://example.com:8080/path for details.";
//         System.out.println("Extracted URLs: " + extractURLs(paragraph));
//         System.out.println("Is Valid URL: " + isValidURL("https://google.com"));
//     }
// }

// Java Keep Alphanumeric Only Practice (Day 68)
// class KeepAlphanumericPractice {
//     public static String keepAlphanumericOnly(String text, boolean keepSpaces) {
//         if (text == null) return "";
//         if (keepSpaces) {
//             return text.replaceAll("[^a-zA-Z0-9\\s]", "");
//         }
//         return text.replaceAll("[^a-zA-Z0-9]", "");
//     }
//     public static boolean isPureAlphanumeric(String text) {
//         if (text == null || text.isEmpty()) return false;
//         return text.matches("^[a-zA-Z0-9]+$");
//     }
//     public static void main(String[] args) {
//         String raw = "Hello, World! #300 (Day 68)";
//         System.out.println("Strict Alphanumeric: " + keepAlphanumericOnly(raw, false));
//         System.out.println("Keep Spaces: " + keepAlphanumericOnly(raw, true));
//         System.out.println("Is Pure: " + isPureAlphanumeric("Java2026"));
//     }
// }

// Java Remove Parenthesis & Stack Practice (Day 69)
// class RemoveParenthesisPractice {
//     public static String removeParentheses(String text, boolean removeContents) {
//         if (text == null) return "";
//         if (removeContents) {
//             String res = text;
//             while (res.contains("(") && res.contains(")")) {
//                 res = res.replaceAll("\\([^()]*\\)", "");
//             }
//             return res.replaceAll(" +", " ").trim();
//         }
//         return text.replace("(", "").replace(")", "");
//     }
//     public static boolean isBalancedParentheses(String text) {
//         if (text == null) return true;
//         int depth = 0;
//         for (char c : text.toCharArray()) {
//             if (c == '(') depth++;
//             else if (c == ')') {
//                 if (depth == 0) return false;
//                 depth--;
//             }
//         }
//         return depth == 0;
//     }
//     public static void main(String[] args) {
//         String sample = "Python (programming language) 3.10";
//         System.out.println("Remove Parentheses: " + removeParentheses(sample, true));
//         System.out.println("Is Balanced: " + isBalancedParentheses("((a + b))"));
//     }
// }

// Java Remove White Space Practice (Day 70)
// class RemoveWhiteSpacePractice {
//     public static String removeAllWhiteSpace(String text) {
//         if (text == null) return "";
//         return text.replaceAll("\\s+", "");
//     }
//     public static String normalizeWhiteSpace(String text) {
//         if (text == null) return "";
//         return text.replaceAll("\\s+", " ").trim();
//     }
//     public static void main(String[] args) {
//         String raw = "  Java   Language   Practice  \t\n ";
//         System.out.println("Remove All: '" + removeAllWhiteSpace(raw) + "'");
//         System.out.println("Normalized: '" + normalizeWhiteSpace(raw) + "'");
//     }
// Java Remove Zero Practice (Day 71)
// class RemoveZeroPractice {
//     public static String removeAllZeros(String text) {
//         if (text == null) return "";
//         return text.replace("0", "");
//     }
//     public static String removeLeadingZeros(String text) {
//         if (text == null) return "";
//         return text.replaceFirst("^0+", "");
//     }
//     public static void main(String[] args) {
//         String sample = "000102030040.500";
//         System.out.println("Remove All Zeros: " + removeAllZeros(sample));
//         System.out.println("Remove Leading Zeros: " + removeLeadingZeros(sample));
//     }
// Java Longest Non-Repeating Substring Practice (Day 72)
// class LongestNonRepeatPractice {
//     public static int lengthOfLongestSubstring(String s) {
//         if (s == null || s.isEmpty()) return 0;
//         java.util.Map<Character, Integer> map = new java.util.HashMap<>();
//         int maxLen = 0, left = 0;
//         for (int right = 0; right < s.length(); right++) {
//             char c = s.charAt(right);
//             if (map.containsKey(c) && map.get(c) >= left) {
//                 left = map.get(c) + 1;
//             }
//             map.put(c, right);
//             maxLen = Math.max(maxLen, right - left + 1);
//         }
//         return maxLen;
//     }
//     public static void main(String[] args) {
//         String s = "abcabcbb";
//         System.out.println("Longest Non-Repeating Substring Length: " + lengthOfLongestSubstring(s));
//     }
// Java Array Merge Intervals Practice (Day 73)
// class MergeIntervalsPractice {
//     public static int[][] merge(int[][] intervals) {
//         if (intervals.length <= 1) return intervals;
//         java.util.Arrays.sort(intervals, (a, b) -> Integer.compare(a[0], b[0]));
//         java.util.List<int[]> result = new java.util.ArrayList<>();
//         int[] current = intervals[0];
//         result.add(current);
//         for (int[] interval : intervals) {
//             if (interval[0] <= current[1]) {
//                 current[1] = Math.max(current[1], interval[1]);
//             } else {
//                 current = interval;
//                 result.add(current);
//             }
//         }
//         return result.toArray(new int[result.size()][]);
//     }
//     public static void main(String[] args) {
//         int[][] intervals = {{1, 3}, {2, 6}, {8, 10}, {15, 18}};
//         int[][] merged = merge(intervals);
//         System.out.println("Merged Intervals count: " + merged.length);
//     }
// Java Array Missing Element Practice (Day 74)
// class MissingElementPractice {
//     public static int findMissingElement(int[] nums, int n) {
//         int expectedSum = (n * (n + 1)) / 2;
//         int actualSum = 0;
//         for (int num : nums) actualSum += num;
//         return expectedSum - actualSum;
//     }
//     public static int findMissingXOR(int[] nums, int n) {
//         int xorAll = 0;
//         for (int i = 1; i <= n; i++) xorAll ^= i;
//         for (int num : nums) xorAll ^= num;
//         return xorAll;
//     }
//     public static void main(String[] args) {
//         int[] arr = {1, 2, 4, 5, 6};
//         System.out.println("Missing (Sum): " + findMissingElement(arr, 6));
//         System.out.println("Missing (XOR): " + findMissingXOR(arr, 6));
//     }
// Java Array Rotate Practice (Day 75)
// class ArrayRotatePractice {
//     public static void rotateRight(int[] nums, int k) {
//         if (nums == null || nums.length <= 1) return;
//         int n = nums.length;
//         k %= n;
//         reverse(nums, 0, n - 1);
//         reverse(nums, 0, k - 1);
//         reverse(nums, k, n - 1);
//     }
//     private static void reverse(int[] nums, int start, int end) {
//         while (start < end) {
//             int temp = nums[start];
//             nums[start++] = nums[end];
//             nums[end--] = temp;
//         }
//     }
//     public static void main(String[] args) {
//         int[] arr = {1, 2, 3, 4, 5, 6, 7};
//         rotateRight(arr, 3);
//         System.out.println("Rotated Right (k=3): " + java.util.Arrays.toString(arr));
//     }
// }
// Java Array Summary Range Practice (Day 76)
// class ArraySummaryRangePractice {
//     public static java.util.List<String> summaryRanges(int[] nums) {
//         java.util.List<String> result = new java.util.ArrayList<>();
//         if (nums == null || nums.length == 0) return result;
//         int n = nums.length;
//         int start = nums[0];
//         for (int i = 1; i < n; i++) {
//             if (nums[i] != nums[i - 1] + 1) {
//                 if (start == nums[i - 1]) {
//                     result.add(String.valueOf(start));
//                 } else {
//                     result.add(start + "->" + nums[i - 1]);
//                 }
//                 start = nums[i];
//             }
//         }
//         if (start == nums[n - 1]) {
//             result.add(String.valueOf(start));
//         } else {
//             result.add(start + "->" + nums[n - 1]);
//         }
//         return result;
//     }
//     public static void main(String[] args) {
//         int[] arr = {0, 1, 2, 4, 5, 7};
//         System.out.println("Summary Ranges: " + summaryRanges(arr));
//     }
// }
// Java Array Two Sum Practice (Day 77)
// class ArrayTwoSumPractice {
//     public static int[] twoSum(int[] nums, int target) {
//         java.util.Map<Integer, Integer> map = new java.util.HashMap<>();
//         for (int i = 0; i < nums.length; i++) {
//             int complement = target - nums[i];
//             if (map.containsKey(complement)) {
//                 return new int[] { map.get(complement), i };
//             }
//             map.put(nums[i], i);
//         }
//         return new int[] {};
//     }
//     public static void main(String[] args) {
//         int[] arr = {2, 7, 11, 15};
//         int[] res = twoSum(arr, 9);
//         System.out.println("Two Sum Indices: " + java.util.Arrays.toString(res));
//     }
// }
// Java Bubble Sort Practice (Day 78)
// class BubbleSortPractice {
//     public static void bubbleSort(int[] arr) {
//         if (arr == null || arr.length <= 1) return;
//         int n = arr.length;
//         for (int i = 0; i < n - 1; i++) {
//             boolean swapped = false;
//             for (int j = 0; j < n - 1 - i; j++) {
//                 if (arr[j] > arr[j + 1]) {
//                     int temp = arr[j];
//                     arr[j] = arr[j + 1];
//                     arr[j + 1] = temp;
//                     swapped = true;
//                 }
//             }
//             if (!swapped) break;
//         }
//     }
//     public static void main(String[] args) {
//         int[] arr = {64, 34, 25, 12, 22, 11, 90};
//         bubbleSort(arr);
//         System.out.println("Bubble Sorted Array: " + java.util.Arrays.toString(arr));
//     }
// }
// Java Insertion Sort Practice (Day 79)
// class InsertionSortPractice {
//     public static void insertionSort(int[] arr) {
//         if (arr == null || arr.length <= 1) return;
//         int n = arr.length;
//         for (int i = 1; i < n; i++) {
//             int key = arr[i];
//             int j = i - 1;
//             while (j >= 0 && arr[j] > key) {
//                 arr[j + 1] = arr[j];
//                 j--;
//             }
//             arr[j + 1] = key;
//         }
//     }
//     public static void main(String[] args) {
//         int[] arr = {12, 11, 13, 5, 6};
//         insertionSort(arr);
//         System.out.println("Insertion Sorted Array: " + java.util.Arrays.toString(arr));
//     }
// }
// Java Selection Sort Practice (Day 80)
// class SelectionSortPractice {
//     public static void selectionSort(int[] arr) {
//         if (arr == null || arr.length <= 1) return;
//         int n = arr.length;
//         for (int i = 0; i < n - 1; i++) {
//             int minIdx = i;
//             for (int j = i + 1; j < n; j++) {
//                 if (arr[j] < arr[minIdx]) {
//                     minIdx = j;
//                 }
//             }
//             if (minIdx != i) {
//                 int temp = arr[i];
//                 arr[i] = arr[minIdx];
//                 arr[minIdx] = temp;
//             }
//         }
//     }
//     public static void main(String[] args) {
//         int[] arr = {64, 25, 12, 22, 11};
//         selectionSort(arr);
//         System.out.println("Selection Sorted Array: " + java.util.Arrays.toString(arr));
//     }
// }
// Java Shell Sort Practice (Day 81)
// class ShellSortPractice {
//     public static void shellSort(int[] arr) {
//         if (arr == null || arr.length <= 1) return;
//         int n = arr.length;
//         for (int gap = n / 2; gap > 0; gap /= 2) {
//             for (int i = gap; i < n; i++) {
//                 int temp = arr[i];
//                 int j = i;
//                 while (j >= gap && arr[j - gap] > temp) {
//                     arr[j] = arr[j - gap];
//                     j -= gap;
//                 }
//                 arr[j] = temp;
//             }
//         }
//     }
//     public static void main(String[] args) {
//         int[] arr = {64, 34, 25, 12, 22, 11, 90};
//         shellSort(arr);
//         System.out.println("Shell Sorted Array: " + java.util.Arrays.toString(arr));
//     }
// }
// Java Merge Sort Practice (Day 82)
// class MergeSortPractice {
//     public static void mergeSort(int[] arr, int left, int right) {
//         if (left < right) {
//             int mid = left + (right - left) / 2;
//             mergeSort(arr, left, mid);
//             mergeSort(arr, mid + 1, right);
//             merge(arr, left, mid, right);
//         }
//     }
//     private static void merge(int[] arr, int left, int mid, int right) {
//         int n1 = mid - left + 1;
//         int n2 = right - mid;
//         int[] L = new int[n1];
//         int[] R = new int[n2];
//         for (int i = 0; i < n1; ++i) L[i] = arr[left + i];
//         for (int j = 0; j < n2; ++j) R[j] = arr[mid + 1 + j];
//         int i = 0, j = 0, k = left;
//         while (i < n1 && j < n2) {
//             if (L[i] <= R[j]) {
//                 arr[k++] = L[i++];
//             } else {
//                 arr[k++] = R[j++];
//             }
//         }
//         while (i < n1) arr[k++] = L[i++];
//         while (j < n2) arr[k++] = R[j++];
//     }
//     public static void main(String[] args) {
//         int[] arr = {38, 27, 43, 3, 9, 82, 10};
//         mergeSort(arr, 0, arr.length - 1);
//         System.out.println("Merge Sorted Array: " + java.util.Arrays.toString(arr));
//     }
// }
// Java Quick Sort Practice (Day 83)
// class QuickSortPractice {
//     public static void quickSort(int[] arr, int low, int high) {
//         if (low < high) {
//             int p = partition(arr, low, high);
//             quickSort(arr, low, p - 1);
//             quickSort(arr, p + 1, high);
//         }
//     }
//     private static int partition(int[] arr, int low, int high) {
//         int pivot = arr[high];
//         int i = low - 1;
//         for (int j = low; j < high; j++) {
//             if (arr[j] <= pivot) {
//                 i++;
//                 int temp = arr[i];
//                 arr[i] = arr[j];
//                 arr[j] = temp;
//             }
//         }
//         int temp = arr[i + 1];
//         arr[i + 1] = arr[high];
//         arr[high] = temp;
//         return i + 1;
//     }
//     public static void main(String[] args) {
//         int[] arr = {10, 80, 30, 90, 40, 50, 70};
//         quickSort(arr, 0, arr.length - 1);
//         System.out.println("Quick Sorted Array: " + java.util.Arrays.toString(arr));
//     }
// }

// Java Sequential Search Practice (Day 84)
// class SequentialSearchPractice {
//     // Standard Sequential Search: O(n) worst/avg, O(1) best
//     public static int sequentialSearch(int[] arr, int target) {
//         for (int i = 0; i < arr.length; i++) {
//             if (arr[i] == target) return i;
//         }
//         return -1;
//     }
//     // Knuth's Sentinel Linear Search: eliminates boundary check (i < arr.length)
//     public static int sentinelSearch(int[] arr, int target) {
//         int n = arr.length;
//         if (n == 0) return -1;
//         int last = arr[n - 1];
//         arr[n - 1] = target; // Sentinel placed at end
//         int i = 0;
//         while (arr[i] != target) {
//             i++;
//         }
//         arr[n - 1] = last; // Restore original value
//         if (i < n - 1 || last == target) return i;
//         return -1;
//     }
//     // Ordered Sequential Search on ascending array with early exit
//     public static int orderedSearch(int[] arr, int target) {
//         for (int i = 0; i < arr.length; i++) {
//             if (arr[i] == target) return i;
//             if (arr[i] > target) break; // Early termination on sorted array
//         }
//         return -1;
//     }
//     public static void main(String[] args) {
//         int[] arr = {12, 34, 45, 67, 89, 90};
//         System.out.println("Sequential Search index for 45: " + sequentialSearch(arr, 45));
//         System.out.println("Sentinel Search index for 67: " + sentinelSearch(arr, 67));
//         System.out.println("Ordered Search index for 50 (miss): " + orderedSearch(arr, 50));
//     }
// }

// Java A Power by B Practice (Day 86)
// class APowerByBPractice {
//     // Iterative Binary Exponentiation: O(log B) time, O(1) space
//     public static double power(double a, int b) {
//         if (a == 0) return b < 0 ? Double.POSITIVE_INFINITY : (b == 0 ? 1.0 : 0.0);
//         long exp = b;
//         if (exp < 0) {
//             a = 1.0 / a;
//             exp = -exp;
//         }
//         double ans = 1.0;
//         double currBase = a;
//         while (exp > 0) {
//             if ((exp & 1) == 1) {
//                 ans *= currBase;
//             }
//             currBase *= currBase;
//             exp >>= 1;
//         }
//         return ans;
//     }
//     // Modular Exponentiation: (base^exp) % mod in O(log exp)
//     public static long modularPower(long base, long exp, long mod) {
//         if (mod == 1) return 0;
//         long ans = 1;
//         long curr = base % mod;
//         while (exp > 0) {
//             if ((exp & 1) == 1) {
//                 ans = (ans * curr) % mod;
//             }
//             curr = (curr * curr) % mod;
//             exp >>= 1;
//         }
//         return ans;
//     }
//     public static void main(String[] args) {
//         System.out.println("2.0 ^ 10 = " + power(2.0, 10));
//         System.out.println("2.0 ^ -3 = " + power(2.0, -3));
//         System.out.println("7 ^ 256 mod 1000000007 = " + modularPower(7, 256, 1000000007));
//     }
// }

// Java Fibonacci Practice (Day 87)
// class FibonacciPractice {
//     // Fast Doubling: O(log n) time, O(log n) recursion stack
//     public static long[] fibPair(int n) {
//         if (n == 0) return new long[]{0, 1};
//         long[] p = fibPair(n >> 1);
//         long c = p[0] * (2 * p[1] - p[0]);
//         long d = p[0] * p[0] + p[1] * p[1];
//         if ((n & 1) == 1) return new long[]{d, c + d};
//         return new long[]{c, d};
//     }
//     public static long fibFast(int n) {
//         return fibPair(n)[0];
//     }
//     // Bottom-Up Iterative: O(n) time, O(1) space
//     public static long fibIterative(int n) {
//         if (n <= 1) return n;
//         long a = 0, b = 1;
//         for (int i = 2; i <= n; i++) {
//             long next = a + b;
//             a = b;
//             b = next;
//         }
//         return b;
//     }
//     public static void main(String[] args) {
//         System.out.println("Fib(10) = " + fibFast(10));
//         System.out.println("Fib(20) = " + fibFast(20));
//         System.out.println("Fib(50) = " + fibFast(50));
//     }
// }

// Java Factorial Practice (Day 88)
// class FactorialPractice {
//     // BigInteger binary split or long iterative
//     public static long factorial(int n) {
//         if (n < 0) throw new IllegalArgumentException("n must be non-negative");
//         long ans = 1;
//         for (int i = 2; i <= n; i++) {
//             ans *= i;
//         }
//         return ans;
//     }
//     // Trailing zeroes using Legendre's Formula
//     public static int trailingZeroes(int n) {
//         int count = 0;
//         while (n >= 5) {
//             count += n / 5;
//             n /= 5;
//         }
//         return count;
//     }
//     public static void main(String[] args) {
//         System.out.println("10! = " + factorial(10));
//         System.out.println("Trailing zeroes in 100! = " + trailingZeroes(100));
//     }
// }

// Java Greatest GCD Practice (Day 89)
// class GreatestGCDPractice {
//     // Euclidean Algorithm: O(log(min(a, b)))
//     public static long gcd(long a, long b) {
//         a = Math.abs(a);
//         b = Math.abs(b);
//         while (b != 0) {
//             long temp = b;
//             b = a % b;
//             a = temp;
//         }
//         return a;
//     }
//     // Least Common Multiple (LCM)
//     public static long lcm(long a, long b) {
//         if (a == 0 || b == 0) return 0;
//         return Math.abs(a * b) / gcd(a, b);
//     }
//     public static void main(String[] args) {
//         System.out.println("GCD(252, 105) = " + gcd(252, 105));
//         System.out.println("LCM(12, 18) = " + lcm(12, 18));
//     }
// }

// Java Sum of List (Recursion) Practice (Day 90)
// class SumListRecursionPractice {
//     // Index-based recursion: O(n) time, O(n) space
//     public static long sumRecursive(int[] arr, int index) {
//         if (index >= arr.length) return 0;
//         return arr[index] + sumRecursive(arr, index + 1);
//     }
//     // Divide-and-conquer binary split: O(n) time, O(log n) stack space
//     public static long sumDivideConquer(int[] arr, int low, int high) {
//         if (low > high) return 0;
//         if (low == high) return arr[low];
//         int mid = (low + high) / 2;
//         return sumDivideConquer(arr, low, mid) + sumDivideConquer(arr, mid + 1, high);
//     }
//     public static void main(String[] args) {
//         int[] sample = {1, 2, 3, 4, 5, 6, 7, 8, 9, 10};
//         System.out.println("Sum (Linear Recursive): " + sumRecursive(sample, 0));
//         System.out.println("Sum (Divide & Conquer): " + sumDivideConquer(sample, 0, sample.length - 1));
//     }
// }

// Java 3Sum Practice (Day 91)
// class ThreeSumPractice {
//     // Sorted Two-Pointer: O(n^2) time, O(1) auxiliary space
//     public static List<List<Integer>> threeSum(int[] nums) {
//         Arrays.sort(nums);
//         List<List<Integer>> res = new ArrayList<>();
//         for (int i = 0; i < nums.length - 2; i++) {
//             if (i > 0 && nums[i] == nums[i - 1]) continue;
//             if (nums[i] > 0) break;
//             int left = i + 1, right = nums.length - 1;
//             while (left < right) {
//                 int sum = nums[i] + nums[left] + nums[right];
//                 if (sum < 0) left++;
//                 else if (sum > 0) right--;
//                 else {
//                     res.add(Arrays.asList(nums[i], nums[left], nums[right]));
//                     while (left < right && nums[left] == nums[left + 1]) left++;
//                     while (left < right && nums[right] == nums[right - 1]) right--;
//                     left++;
//                     right--;
//                 }
//             }
//         }
//         return res;
//     }
//     public static void main(String[] args) {
//         int[] nums = {-1, 0, 1, 2, -1, -4};
//         System.out.println("3Sum triplets: " + threeSum(nums));
//     }
// }

// Java Print Words Vertically Practice (Day 92)
// class PrintWordsVerticallyPractice {
//     public static List<String> printVertically(String s) {
//         String[] words = s.trim().split("\\s+");
//         int maxLen = 0;
//         for (String w : words) {
//             maxLen = Math.max(maxLen, w.length());
//         }
//         List<String> res = new ArrayList<>();
//         for (int col = 0; col < maxLen; col++) {
//             StringBuilder sb = new StringBuilder();
//             for (String w : words) {
//                 sb.append(col < w.length() ? w.charAt(col) : ' ');
//             }
//             // Strip strictly trailing whitespace
//             int end = sb.length() - 1;
//             while (end >= 0 && sb.charAt(end) == ' ') end--;
//             res.add(sb.substring(0, end + 1));
//         }
//         return res;
//     }
//     public static void main(String[] args) {
//         System.out.println(printVertically("TO BE OR NOT TO BE"));
//     }
// }

// Java Reshape the Matrix Practice (Day 93)
// class ReshapeMatrixPractice {
//     // Single-Pass Divmod Mapping: O(m*n) time, O(1) auxiliary space
//     public static int[][] matrixReshape(int[][] mat, int r, int c) {
//         int m = mat.length, n = mat[0].length;
//         if (m * n != r * c) return mat;
//         int[][] res = new int[r][c];
//         for (int i = 0; i < m * n; i++) {
//             res[i / c][i % c] = mat[i / n][i % n];
//         }
//         return res;
//     }
//     public static void main(String[] args) {
//         int[][] mat = {{1, 2}, {3, 4}};
//         int[][] reshaped = matrixReshape(mat, 1, 4);
//         System.out.println(Arrays.deepToString(reshaped));
//     }
// }

// Java Longest Common Prefix Practice (Day 94)
// class LongestCommonPrefixPractice {
//     // Lexicographical Sort Endpoints: O(N*L log N)
//     public static String longestCommonPrefix(String[] strs) {
//         if (strs == null || strs.length == 0) return "";
//         Arrays.sort(strs);
//         String first = strs[0];
//         String last = strs[strs.length - 1];
//         int i = 0;
//         while (i < first.length() && i < last.length() && first.charAt(i) == last.charAt(i)) {
//             i++;
//         }
//         return first.substring(0, i);
//     }
//     public static void main(String[] args) {
//         String[] words = {"flower", "flow", "flight"};
//         System.out.println("LCP: " + longestCommonPrefix(words));
//     }
// }

// Java Partition Labels Practice (Day 95)
// class PartitionLabelsPractice {
//     // Greedy Two-Pointer: O(n) time, O(1) space
//     public static List<Integer> partitionLabels(String s) {
//         int[] last = new int[26];
//         for (int i = 0; i < s.length(); i++) {
//             last[s.charAt(i) - 'a'] = i;
//         }
//         List<Integer> res = new ArrayList<>();
//         int start = 0, end = 0;
//         for (int i = 0; i < s.length(); i++) {
//             end = Math.max(end, last[s.charAt(i) - 'a']);
//             if (i == end) {
//                 res.add(end - start + 1);
//                 start = i + 1;
//             }
//         }
//         return res;
//     }
//     public static void main(String[] args) {
//         System.out.println(partitionLabels("ababcbacadefegdehijhklij"));
//     }
// }

// Java Jump Game Practice (Day 96)
// class JumpGamePractice {
//     // Greedy Maximum Reach: O(n) time, O(1) space
//     public static boolean canJump(int[] nums) {
//         int maxReach = 0;
//         for (int i = 0; i < nums.length; i++) {
//             if (i > maxReach) return false;
//             maxReach = Math.max(maxReach, i + nums[i]);
//             if (maxReach >= nums.length - 1) return true;
//         }
//         return true;
//     }
//     public static void main(String[] args) {
//         System.out.println(canJump(new int[]{2, 3, 1, 1, 4}));
//         System.out.println(canJump(new int[]{3, 2, 1, 0, 4}));
//     }
// }

// Java Search in Rotated Sorted Array Practice (Day 97)
// class SearchRotatedPractice {
//     // One-Pass Modified Binary Search: O(log n) time, O(1) space
//     public static int search(int[] nums, int target) {
//         int lo = 0, hi = nums.length - 1;
//         while (lo <= hi) {
//             int mid = lo + (hi - lo) / 2;
//             if (nums[mid] == target) return mid;
//             if (nums[lo] <= nums[mid]) {
//                 if (nums[lo] <= target && target < nums[mid]) hi = mid - 1;
//                 else lo = mid + 1;
//             } else {
//                 if (nums[mid] < target && target <= nums[hi]) lo = mid + 1;
//                 else hi = mid - 1;
//             }
//         }
//         return -1;
//     }
//     // LeetCode 81: Search with duplicates: O(log n) avg, O(n) worst case
//     public static boolean searchDuplicates(int[] nums, int target) {
//         int lo = 0, hi = nums.length - 1;
//         while (lo <= hi) {
//             int mid = lo + (hi - lo) / 2;
//             if (nums[mid] == target) return true;
//             if (nums[lo] == nums[mid] && nums[mid] == nums[hi]) {
//                 lo++; hi--;
//             } else if (nums[lo] <= nums[mid]) {
//                 if (nums[lo] <= target && target < nums[mid]) hi = mid - 1;
//                 else lo = mid + 1;
//             } else {
//                 if (nums[mid] < target && target <= nums[hi]) lo = mid + 1;
//                 else hi = mid - 1;
//             }
//         }
//         return false;
//     }
//     public static void main(String[] args) {
//         System.out.println(search(new int[]{4, 5, 6, 7, 0, 1, 2}, 0));
//         System.out.println(searchDuplicates(new int[]{2, 5, 6, 0, 0, 1, 2}, 0));
//     }
// }

// Java Maximum Area of a Piece of Cake After Horizontal and Vertical Cuts (Day 98)
// class MaxAreaCakeCutsPractice {
//     // Greedy Sorting Approach: O(H log H + W log W) time, O(1) space
//     public static int maxArea(int h, int w, int[] horizontalCuts, int[] verticalCuts) {
//         java.util.Arrays.sort(horizontalCuts);
//         java.util.Arrays.sort(verticalCuts);
//         long maxH = horizontalCuts[0];
//         for (int i = 1; i < horizontalCuts.length; i++) {
//             maxH = Math.max(maxH, (long) horizontalCuts[i] - horizontalCuts[i - 1]);
//         }
//         maxH = Math.max(maxH, (long) h - horizontalCuts[horizontalCuts.length - 1]);
//         long maxW = verticalCuts[0];
//         for (int i = 1; i < verticalCuts.length; i++) {
//             maxW = Math.max(maxW, (long) verticalCuts[i] - verticalCuts[i - 1]);
//         }
//         maxW = Math.max(maxW, (long) w - verticalCuts[verticalCuts.length - 1]);
//         return (int) ((maxH * maxW) % 1000000007L);
//     }
//     public static void main(String[] args) {
//         System.out.println(maxArea(5, 4, new int[]{1, 2, 4}, new int[]{1, 3})); // 4
//         System.out.println(maxArea(5, 4, new int[]{3, 1}, new int[]{1}));       // 6
//     }
// }

// Java Find the Student that Will Replace the Chalk (Day 99)
// class ChalkReplacerPractice {
//     // Linear Scan after modulo: O(n) time, O(1) space
//     public static int chalkReplacer(int[] chalk, int k) {
//         long total = 0;
//         for (int c : chalk) total += c;
//         k = (int) (k % total);
//         for (int i = 0; i < chalk.length; i++) {
//             if (k < chalk[i]) return i;
//             k -= chalk[i];
//         }
//         return 0;
//     }
//     public static void main(String[] args) {
//         System.out.println(chalkReplacer(new int[]{5, 1, 5}, 22)); // 0
//         System.out.println(chalkReplacer(new int[]{3, 4, 1, 2}, 25)); // 1
//     }
// }

// Java Unique Paths Practice (Day 100)
// class UniquePathsPractice {
//     // Combinatorics approach: O(min(m, n)) time, O(1) space
//     public static int uniquePaths(int m, int n) {
//         long ans = 1;
//         int k = Math.min(m - 1, n - 1);
//         int total = m + n - 2;
//         for (int i = 1; i <= k; i++) {
//             ans = ans * (total - i + 1) / i;
//         }
//         return (int) ans;
//     }
//     // LeetCode 63: Unique Paths II with Obstacles
//     public static int uniquePathsWithObstacles(int[][] obstacleGrid) {
//         int n = obstacleGrid[0].length;
//         int[] dp = new int[n];
//         dp[0] = obstacleGrid[0][0] == 1 ? 0 : 1;
//         for (int[] row : obstacleGrid) {
//             for (int j = 0; j < n; j++) {
//                 if (row[j] == 1) dp[j] = 0;
//                 else if (j > 0) dp[j] += dp[j - 1];
//             }
//         }
//         return dp[n - 1];
//     }
//     public static void main(String[] args) {
//         System.out.println(uniquePaths(3, 7)); // 28
//         System.out.println(uniquePaths(3, 2)); // 3
//     }
// }

// Java Stock with Transaction Fee Practice (Day 101)
// class StockWithFeePractice {
//     // State Machine DP: O(n) time, O(1) space
//     public static int maxProfit(int[] prices, int fee) {
//         int hold = -prices[0];
//         int cash = 0;
//         for (int i = 1; i < prices.length; i++) {
//             hold = Math.max(hold, cash - prices[i]);
//             cash = Math.max(cash, hold + prices[i] - fee);
//         }
//         return cash;
//     }
//     public static void main(String[] args) {
//         System.out.println(maxProfit(new int[]{1, 3, 2, 8, 4, 9}, 2)); // 8
//         System.out.println(maxProfit(new int[]{1, 3, 7, 5, 10, 3}, 3)); // 6
//     }
// }

// Java Valid Sudoku Practice (Day 102)
// class ValidSudokuPractice {
//     // Single-Pass Bitmask Validation: O(1) time, O(1) space
//     public static boolean isValidSudoku(char[][] board) {
//         int[] rows = new int[9];
//         int[] cols = new int[9];
//         int[] boxes = new int[9];
//         for (int r = 0; r < 9; r++) {
//             for (int c = 0; c < 9; c++) {
//                 if (board[r][c] == '.') continue;
//                 int val = board[r][c] - '0';
//                 int bit = 1 << val;
//                 int boxIdx = (r / 3) * 3 + (c / 3);
//                 if ((rows[r] & bit) != 0 || (cols[c] & bit) != 0 || (boxes[boxIdx] & bit) != 0) {
//                     return false;
//                 }
//                 rows[r] |= bit;
//                 cols[c] |= bit;
//                 boxes[boxIdx] |= bit;
//             }
//         }
//         return true;
//     }
//     public static void main(String[] args) {
//         char[][] b = {
//             {'5','3','.','.','7','.','.','.','.'},
//             {'6','.','.','1','9','5','.','.','.'},
//             {'.','9','8','.','.','.','.','6','.'},
//             {'8','.','.','.','6','.','.','.','3'},
//             {'4','.','.','8','.','3','.','.','1'},
//             {'7','.','.','.','2','.','.','.','6'},
//             {'.','6','.','.','.','.','2','8','.'},
//             {'.','.','.','4','1','9','.','.','5'},
//             {'.','.','.','.','8','.','.','7','9'}
//         };
//         System.out.println(isValidSudoku(b)); // true
//     }
// }

// Java Unique Email Addresses Practice (Day 103)
// class UniqueEmailAddressesPractice {
//     // Normalization and HashSet: O(N * L) time, O(N * L) space
//     public static int numUniqueEmails(String[] emails) {
//         java.util.Set<String> set = new java.util.HashSet<>();
//         for (String email : emails) {
//             String[] parts = email.split("@");
//             String local = parts[0].split("\\+")[0].replace(".", "");
//             set.add(local + "@" + parts[1]);
//         }
//         return set.size();
//     }
//     public static void main(String[] args) {
//         String[] emails = {
//             "test.email+alex@leetcode.com",
//             "test.e.mail+bob.cathy@leetcode.com",
//             "testemail+david@lee.tcode.com"
//         };
//         System.out.println(numUniqueEmails(emails)); // 2
//     }
// }

// Java Intersection of Two Arrays II Practice (Day 104)
// class IntersectionPractice {
//     // HashMap Frequency approach: O(N + M) time, O(min(N, M)) space
//     public static int[] intersect(int[] nums1, int[] nums2) {
//         if (nums1.length > nums2.length) return intersect(nums2, nums1);
//         java.util.Map<Integer, Integer> map = new java.util.HashMap<>();
//         for (int num : nums1) map.put(num, map.getOrDefault(num, 0) + 1);
//         java.util.List<Integer> result = new java.util.ArrayList<>();
//         for (int num : nums2) {
//             int count = map.getOrDefault(num, 0);
//             if (count > 0) {
//                 result.add(num);
//                 map.put(num, count - 1);
//             }
//         }
//         int[] ans = new int[result.size()];
//         for (int i = 0; i < result.size(); i++) ans[i] = result.get(i);
//         return ans;
//     }
//     public static void main(String[] args) {
//         System.out.println(java.util.Arrays.toString(intersect(new int[]{1, 2, 2, 1}, new int[]{2, 2}))); // [2, 2]
//         System.out.println(java.util.Arrays.toString(intersect(new int[]{4, 9, 5}, new int[]{9, 4, 9, 8, 4}))); // [9, 4]
//     }
// }

// Java Subarray Sum Equals K Practice (Day 105)
// class SubarraySumEqualsKPractice {
//     // Prefix Sum + HashMap: O(n) time, O(n) space
//     public static int subarraySum(int[] nums, int k) {
//         java.util.Map<Integer, Integer> map = new java.util.HashMap<>();
//         map.put(0, 1);
//         int sum = 0, count = 0;
//         for (int num : nums) {
//             sum += num;
//             count += map.getOrDefault(sum - k, 0);
//             map.put(sum, map.getOrDefault(sum, 0) + 1);
//         }
//         return count;
//     }
//     public static void main(String[] args) {
//         System.out.println(subarraySum(new int[]{1, 1, 1}, 2)); // 2
//         System.out.println(subarraySum(new int[]{3, 4, 7, 2, -3, 1, 4, 2}, 7)); // 4
//     }
// }

// Java Replace the Substring for Balanced String Practice (Day 106)
// class BalancedStringPractice {
//     // Sliding Window: O(n) time, O(1) space
//     public static int balancedString(String s) {
//         int[] count = new int[128];
//         int n = s.length(), k = n / 4;
//         for (char c : s.toCharArray()) count[c]++;
//         if (count['Q'] == k && count['W'] == k && count['E'] == k && count['R'] == k) return 0;
//         int best = n, left = 0;
//         for (int right = 0; right < n; right++) {
//             count[s.charAt(right)]--;
//             while (left < n && count['Q'] <= k && count['W'] <= k && count['E'] <= k && count['R'] <= k) {
//                 best = Math.min(best, right - left + 1);
//                 count[s.charAt(left++)]++;
//             }
//         }
//         return best;
//     }
//     public static void main(String[] args) {
//         System.out.println(balancedString("QQWE")); // 1
//         System.out.println(balancedString("QQQW")); // 2
//     }
// }

public class main{









  public static void main(String[] args){
    Scanner sc = new Scanner(System.in);

    int n = sc.nextInt();
    int[] arr = new int [n];

    for(int i=0;i<n;i++){
      arr[i]=sc.nextInt();
    }
    int max = arr[0];
    
    for (int i=0;i<n;i++){
      if(arr[i]>max){
        max=arr[i];
      }
    }
    System.out.println(max);
  }
}







