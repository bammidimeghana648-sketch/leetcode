class Solution:
    def reverseString(self, s: list[str]) -> None:
        def rev(b,e):
            if b>=e:
                return
            s[b],s[e]=s[e],s[b]
            rev(b+1,e-1)
        rev(0,len(s)-1)