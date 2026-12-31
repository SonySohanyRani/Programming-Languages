class Solution {
    public ArrayList<Student> sortMarks(Student[] arr) {
        Arrays.sort(arr, (a, b) -> {
            if (b.marks != a.marks) {
                return Integer.compare(b.marks, a.marks); // descending marks
            }
            return a.name.compareTo(b.name); // ascending lexicographical name
        });
        
        return new ArrayList<>(Arrays.asList(arr));
    }
}