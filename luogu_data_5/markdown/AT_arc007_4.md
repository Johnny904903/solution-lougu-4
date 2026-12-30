# AT_arc007_4 [ARC007D] 破れた宿題

- 难度：提高+/省选−（difficulty=5）
- 提供者：洛谷
- 时间限制：2000 ms
- 内存限制：65536 KB
- 题目链接：https://www.luogu.com.cn/problem/AT_arc007_4

## 题目描述

高桥君正在解答一道数学作业题，需要写出等差数列的初项和公差。  
等差数列是指相邻两个数字之间的差为定值的数字序列，最前面的数字称为初项，数字间的定值称为公差，最后一个数字称为末项。  
不过高桥君不小心把作业上的数列没有用空格或逗号分隔，而是直接作为一个由 $0$ 到 $9$ 组成的字符串抄在了笔记本上。  
更糟糕的是，由于笔记本保存不当，笔记本的一部分被撕掉了。  
被撕掉的部分只涉及初项和末项，但可以确认至少初项的一部分还保留着。  
现在给定这样一个字符串，请你推测原来的等差数列，并输出其初项和公差。  

初项和公差均为大于等于 $1$ 的整数。如果有多个解，请输出初项最小的那个；如果初项相同，则输出公差最小的那个。  
另外，像 $003$ 或 $012$ 这样前面带有多余 $0$ 的数字不会出现在抄写下来的数列中。输入格式如下。

## 输入格式

输入仅一行，为等差数列的一部分，长度为 $N$ 的字符串。  
字符串仅由 $0$ 到 $9$ 的数字组成。

## 输出格式

请输出推测出的等差数列的初项和公差，用空格分隔。  
如果有多个解，输出初项最小的那个；如果初项相同，输出公差最小的那个。  
最后请输出换行符。

## 提示

测试数据分为以下 $4$ 种类型，每种类型的 $N$ 取值范围如下。  
只要能对某一类型的所有测试数据输出正确答案，即使对其他类型输出错误，也会获得部分分数。  
- level1（$25$ 分）：$1 \leq N \leq 4$
- level2（$25$ 分）：$1 \leq N \leq 6$
- level3（$25$ 分）：$1 \leq N \leq 200$
- level4（$25$ 分）：$1 \leq N \leq 1,000$

例如：

```
1
```

```
1 1
```

- 也有可能只是一个数字，前后没有被截断，此时最小的初项是 $1$。
- 公差可以是任意正整数，但最小的公差是 $1$。

```
0203
```

```
10 10
```

- $02$ 不是合法数字，所以 $2$ 不能作为初项。
- 初项 $10$ 的 $1$ 被截断，末项 $30$ 的 $0$ 被截断，原数列应为 $102030$。

```
456789101112131415
```

```
4 1
```

- 数列没有被截断，初项为 $4$，公差为 $1$。

```
579111315171921232
```

```
5 2
```

- 末项 $25$ 的 $5$ 被截断。

```
001131261391521651
```

```
100 13
```

- 初项 $100$ 和末项 $178$ 的一部分被截断。

由 ChatGPT 4.1 翻译

## 题解（共 1 篇，已抓取 1 篇）

### 题解 1：AT_arc007_4 [ARC007D] 破れた宿題题解

- 作者：Y204335（UID 360974）
- 发布时间：2024-11-24 16:00
- 点赞：1
- 原文链接：https://www.luogu.com.cn/article/yfyiccdw

# \[ARC007D] 破れた宿題

## 题目大意

给定字符串 $s$，其为一个无前导零的等差数列在首尾项分别缺失前后缀（不完全缺失）后，每个数字头尾相连得到，问所有可能的原始等差数列中首项最小的等差数列（有多个输出公差最小的）的首项和公差。

## 题目分析

由于要求首项最小，所以可以将第一个数字以及之后一段连续的零作为首项，当第一个数字为零时，在前面加一个一即可，由于该等差数列可以只有两项，所以这一定是有解的。

然后枚举第二项的长度，暴力检验之后的项是否合法，取第一种合法的情况即可。

由于数字很大，需要写高精度，代码中的高精度实现不是很好，但能用。

实现的细节有点多，要注意公差不能为零，在只有两项时需要通过在尾项后补零来处理，当第一项的长度为总长时需要特判（后面全是零时）。

时间复杂度 $O(n^2)$。

## 代码

```cpp
#include <bits/stdc++.h>
#define out()     \
    {             \
        flag = 0; \
        break;    \
    }
using namespace std;
int n, len, nw;
bool flag;
string s, fir, diff, sec, nxt;
string operator+(string a, string b)
{
    string res;
    int nxt = 0;
    if (a.size() > b.size())
        swap(a, b);
    reverse(a.begin(), a.end());
    reverse(b.begin(), b.end());
    for (int i = 0; i < (int)a.size(); i++) {
        res += (char)((nxt + a[i] - '0' + b[i] - '0') % 10 + '0');
        nxt = (nxt + a[i] - '0' + b[i] - '0') / 10;
    }
    for (int i = a.size(); i < (int)b.size(); i++) {
        res += (char)((nxt + b[i] - '0') % 10 + '0');
        nxt = (nxt + b[i] - '0') / 10;
    }
    if (nxt)
        res += (char)(nxt + '0');
    reverse(res.begin(), res.end());
    return res;
}
bool operator<(string a, string b)
{
    if (a.size() < b.size())
        return 1;
    if (a.size() > b.size())
        return 0;
    for (int i = 0; i < (int)a.size(); i++) {
        if (a[i] < b[i])
            return 1;
        else if (a[i] > b[i])
            return 0;
    }
    return 0;
}
bool operator<=(string a, string b)
{
    if (a.size() < b.size())
        return 1;
    if (a.size() > b.size())
        return 0;
    for (int i = 0; i < (int)a.size(); i++) {
        if (a[i] < b[i])
            return 1;
        else if (a[i] > b[i])
            return 0;
    }
    return 1;
}
string operator-(string a, string b)
{
    string res;
    int nxt = 0;
    if (a < b)
        return "0";
    reverse(a.begin(), a.end());
    reverse(b.begin(), b.end());
    for (int i = 0; i < (int)b.size(); i++) {
        int temp = a[i] - b[i] + nxt;
        if (temp < 0) {
            temp += 10;
            nxt = -1;
        } else
            nxt = 0;
        res += (char)(temp + '0');
    }
    for (int i = b.size(); i < (int)a.size(); i++) {
        int temp = a[i] - '0' + nxt;
        if (temp < 0) {
            temp += 10;
            nxt = -1;
        } else
            nxt = 0;
        res += (char)(temp + '0');
    }
    while (res.back() == '0')
        res.pop_back();
    reverse(res.begin(), res.end());
    return res;
}
int main()
{
    ios::sync_with_stdio(0);
    cin.tie(nullptr);
    cin >> s;
    n = s.size();
    s = '#' + s;
    if (s[1] == '0') {
        fir = "1";
        for (int i = 1; i <= n && s[i] == '0'; i++) {
            len = i;
            fir += '0';
        }
    } else {
        fir = s[1];
        len = 1;
        for (int i = 2; i <= n && s[i] == '0'; i++) {
            len = i;
            fir += '0';
        }
    }
    if (len == n) {
        cout << fir << ' ' << 1 << '\n';
        return 0;
    }
    for (int i = len + 1; i <= n; i++) {
        sec += s[i];
        if (sec <= fir)
            continue;
        diff = sec - fir;
        nw = i + 1;
        nxt = sec;
        flag = 1;
        while (nw <= n) {
            nxt = nxt + diff;
            for (int j = nw; j <= min(nw + (int)nxt.size() - 1, n); j++) {
                if (s[j] != nxt[j - nw])
                    out();
            }
            nw += nxt.size();
        }
        if (flag) {
            cout << fir << ' ' << diff << '\n';
            return 0;
        }
    }
    while (sec < fir || (sec == fir && (int)sec.size() == n - len))
        sec += '0';
    if (sec == fir) {
        cout << fir << ' ' << 1 << '\n';
        return 0;
    }
    cout << fir << ' ' << sec - fir << '\n';
    return 0;
}
```

---

