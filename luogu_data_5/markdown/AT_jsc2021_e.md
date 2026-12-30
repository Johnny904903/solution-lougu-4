# AT_jsc2021_e Level K Palindrome

- 难度：提高+/省选−（difficulty=5）
- 提供者：洛谷
- 时间限制：2000 ms
- 内存限制：1048576 KB
- 题目链接：https://www.luogu.com.cn/problem/AT_jsc2021_e

## 题目描述

高桥君为了表达对すぬけ君的感谢，决定送给他一个等级为 $K$ 的回文。等级为 $L$ 的回文（$L$ 是大于等于 $0$ 的整数）定义如下：

- 记字符串 $s$ 的左右反转为 $\mathrm{rev}(s)$。
- 当字符串 $s$ 满足 $s = \mathrm{rev}(s)$ 时，称 $s$ 为回文。
- 空字符串和非回文字符串被定义为等级 $0$ 的回文。
- 对于任意**非空**的等级 $L-1$ 的回文 $t$，将 $t$ 和 $\mathrm{rev}(t)$ 按顺序连接得到的字符串是等级 $L$ 的回文。
- 对于任意等级 $L-1$ 的回文 $t$ 和任意字符 $c$，将 $t$、$c$、$\mathrm{rev}(t)$ 按顺序连接得到的字符串是等级 $L$ 的回文。

现在，高桥君有一个字符串 $S$。  
你可以多次（包括 $0$ 次）选择 $S$ 中的一个字符，将其改写为另一个小写英文字母。请判断是否可以通过若干次操作将 $S$ 变为**恰好**等级 $K$ 的回文。如果可以，请输出最少需要的改写次数；如果不可以，请输出 `impossible`。

## 输入格式

输入以如下格式从标准输入读入。

> $K$ $S$

## 输出格式

如果可以构造出恰好等级 $K$ 的回文，输出所需的最小改写次数。  
如果无法构造，输出 `impossible`。

## 样例

### 样例输入 #1

```text
4
aabaaaabaa
```

### 样例输出 #1

```text
0
```

### 样例输入 #2

```text
2
aabaaaabaa
```

### 样例输出 #2

```text
4
```

### 样例输入 #3

```text
3
aabaaaabaa
```

### 样例输出 #3

```text
impossible
```

### 样例输入 #4

```text
5
aabaaaabaa
```

### 样例输出 #4

```text
impossible
```

### 样例输入 #5

```text
2
acaabcbababaaac
```

### 样例输出 #5

```text
6
```

## 提示

### 限制条件

- $K$ 是整数
- $0 \leq K \leq 5 \times 10^5$
- $S$ 由小写英文字母组成
- $1 \leq |S| \leq 5 \times 10^5$

### 样例解释 1

`aabaaaabaa` 的等级计算如下：  
- 空字符串是等级 $0$ 的回文。  
- `a` 是（空字符串）、`a`、（空字符串）顺序连接而成，因此是等级 $1$ 的回文。  
- `aa` 是 `a`、`a` 顺序连接而成，因此是等级 $2$ 的回文。  
- `aabaa` 是 `aa`、`b`、`aa` 顺序连接而成，因此是等级 $3$ 的回文。  
- `aabaaaabaa` 是 `aabaa`、`aabaa` 顺序连接而成，因此是等级 $4$ 的回文。  
因此，`aabaaaabaa` 本身就是等级 $4$ 的回文，不需要任何改写。

### 样例解释 2

例如，将 `aabaaaabaa` 改写为 `acbcaacbca`，可以得到恰好等级 $2$ 的回文。注意，`aabaaaabaa` 并不是等级 $2$ 的回文。

由 ChatGPT 4.1 翻译

## 题解（共 1 篇，已抓取 1 篇）

### 题解 1：AT_jsc2021_e Level K Palindrome题解

- 作者：Y204335（UID 360974）
- 发布时间：2024-11-09 12:11
- 点赞：2
- 原文链接：https://www.luogu.com.cn/article/txih4x9l

# Level K Palindrome

## 题目大意

给出 $k$ 级回文串的定义，给定 $k$ 以及字符串 $S$，问将 $S$ 变为 $k$ 级回文串最少要改变的字符数。

## 题目分析

首先，由于 $0$ 级回文串长度一定不为 $1$（为 $1$ 则一定回文），$x(x>0)$ 级回文串一定不为空，所以可以直接判掉无解的情况。

然后考虑怎样处理，显然如果几个位置需要填同种字母，选择这几个位置中出现次数最多的字母一定最优，由于 $k$ 级回文串的性质，$S$ 一定可以不断被分为左右两个对称的 $k-1$ 级回文串，所以可以每次将字符串折叠（长度除 $2$），记录每个位置折叠前每种字母出现的次数，当当前字符串长度为奇数时，处理中间位置（$\left\lfloor\frac{n}{2}\right\rfloor+1$）的字符。

$S$ 最后会被变为 $0$ 级回文串，由于 $0$ 级回文串本身不能是回文串，所以当该 $0$ 级回文串的最优选择是回文串时，需要选择次优情况，具体实现不难。

时间复杂度 $O(\left|S\right|)$。

## 代码

```cpp
#include <bits/stdc++.h>
using namespace std;
const int N = 5e5 + 10;
int n, k, ans, cnt[N][27], res = 0x3fffffff;
string s;
int main()
{
    ios::sync_with_stdio(0);
    cin.tie(nullptr);
    cin >> k >> s;
    n = s.size();
    s = '#' + s;
    if (k > 20 || (n >> k) == 1 || (k && (n >> (k - 1)) == 0)) {
        cout << "impossible";
        return 0;
    }
    for (int i = 1; i <= n; i++) {
        cnt[i][s[i] - 'a']++;
    }
    for (int i = k; i >= 1; i--) {
        for (int j = 1; j <= n / 2; j++) {
            for (int p = 0; p < 26; p++) {
                cnt[j][p] += cnt[n - j + 1][p];
            }
        }
        if (n & 1) {
            ans += (1 << (k - i)) - *max_element(cnt[n / 2 + 1], cnt[n / 2 + 1] + 26);
        }
        n /= 2;
    }
    if (!n) {
        cout << ans;
        return 0;
    }
    for (int i = 1; i <= n / 2; i++) {
        int id1[2] = { 26, 26 }, id2[2] = { 26, 26 };
        for (int j = 0; j < 26; j++) {
            if (cnt[i][j] > cnt[i][id1[1]]) {
                id1[1] = j;
                if (cnt[i][id1[0]] < cnt[i][id1[1]]) {
                    swap(id1[0], id1[1]);
                }
            }
            if (cnt[n - i + 1][j] > cnt[n - i + 1][id2[1]]) {
                id2[1] = j;
                if (cnt[n - i + 1][id2[0]] < cnt[n - i + 1][id2[1]]) {
                    swap(id2[0], id2[1]);
                }
            }
        }
        if (id1[0] != id2[0])
            res = 0;
        ans += (1 << (k + 1)) - cnt[i][id1[0]] - cnt[n - i + 1][id2[0]];
        res = min({ res, cnt[i][id1[0]] - cnt[i][id1[1]], cnt[n - i + 1][id2[0]] - cnt[n - i + 1][id2[1]] });
    }
    ans += res;
    if (n & 1) {
        ans += (1 << k) - *max_element(cnt[n / 2 + 1], cnt[n / 2 + 1] + 26);
    }
    cout << ans;
    return 0;
}
```

---

