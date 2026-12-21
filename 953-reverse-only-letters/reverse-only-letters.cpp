class Solution {
public:
    string reverseOnlyLetters(string s) {
        int n = s.size();
        char a[100];
        int c = 0;

        for (int i = 0; i < n; i++) {
            if (isalpha(s[i])) {
                a[c++] = s[i];
            }
        }
        int j = c - 1;
        for (int i = 0; i < n; i++) {
            if (isalpha(s[i])) {
                s[i] = a[j--];
            }
        }

        return s;
    }
};