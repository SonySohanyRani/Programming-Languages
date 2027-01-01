class Solution {
    public ArrayList<Integer> checkDoorStatus(int n) {
        ArrayList<Integer> result = new ArrayList<>(n);

        for (int i = 1; i <= n; i++) {
            int s = (int) Math.sqrt(i);
            if (s * s == i) {
                result.add(1);
            } else {
                result.add(0);
            }
        }

        return result;
    }
}