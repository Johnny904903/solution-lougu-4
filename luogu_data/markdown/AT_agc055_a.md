# AT_agc055_a [AGC055A] ABC Identity

- 难度：提高+/省选−（difficulty=4）
- 标签：构造
- 提供者：洛谷
- 时间限制：2000 ms
- 内存限制：1048576 KB
- 题目链接：https://www.luogu.com.cn/problem/AT_agc055_a

## 题目描述

给定一个长度为 $3N$ 的字符串 $S$，其中 $S$ 恰好包含 $N$ 个 `A`、$N$ 个 `B` 和 $N$ 个 `C`。

我们称一个由 `A`、`B`、`C` 组成的字符串 $T$ 是**好字符串**，当且仅当满足以下条件：

- $T$ 的长度能被 $3$ 整除，记为 $3K$。
- $T_1 = T_2 = \ldots = T_K$。
- $T_{K+1} = T_{K+2} = \ldots = T_{2K}$。
- $T_{2K+1} = T_{2K+2} = \ldots = T_{3K}$。
- 字符 $T_1$、$T_{K+1}$、$T_{2K+1}$ 互不相同。

例如，`ABC`、`BBAACC`、`AAACCCBBB` 都是好字符串。

请你找到一种方法，将 $S$ 分解为**不超过 $6$ 个**（不要求连续）的子序列，使得每个子序列都是好字符串。

在本题的限制下，必定存在这样的分解方法。

## 输入格式

输入从标准输入读入，格式如下：

> $N$ $S$

## 输出格式

请输出一个长度为 $3N$ 的、仅包含 $1$ 到 $6$ 的数字的字符串。对于每个 $1 \leq i \leq 6$，将 $S$ 中对应输出为 $i$ 的字符按顺序取出，组成的子序列应为好字符串。若有多种答案，输出任意一种均可。

## 样例

### 样例输入 #1

```text
2
ABCCBA
```

### 样例输出 #1

```text
111222
```

### 样例输入 #2

```text
4
AABCBCAACBCB
```

### 样例输出 #2

```text
111211241244
```

## 提示

### 限制

- $1 \leq N \leq 2 \cdot 10^5$
- 字符串 $S$ 恰好包含 $N$ 个 `A`、$N$ 个 `B`、$N$ 个 `C`。

### 样例解释 1

$S$ 被分为子序列 `ABC` 和 `CBA`，它们都是好字符串。

### 样例解释 2

输出为 $1$ 的位置对应的子序列为 `AABBCC`，输出为 $2$ 的位置对应的子序列为 `CAB`，输出为 $4$ 的位置对应的子序列为 `ACB`，它们都是好字符串。

由 ChatGPT 4.1 翻译

## 题解（共 4 篇，已抓取 4 篇）

### 题解 1：ABC Identity

- 作者：千花秋雨（UID 826079）
- 发布时间：2024-12-09 17:20
- 点赞：2
- 原文链接：https://www.luogu.com.cn/article/j6tup7wk

学校月赛样例 $1$ 输出 $121212$ 给我判成错的了，火大。

枚举 $ABC$ 的 $6$ 种排列，三段里面分别一段一个字母。比如 $ABC$，假设第一段有 $a$ 个 $A$，第二段 $b$ 个 $B$，第三段 $c$ 个 $C$，那么我们只能取到 $\min(a,b,c)$ 这么多来保证数量相等。给它们全部标上标记，下次不能再选了。

因为排序总可以归纳成这 $6$ 种，所以肯定可以分成 $6$ 个序列的。

翻译不是很全，合法序列在原序列中不要求连续，你应该输出一个数字序列，不同的数字象征着所分成的不同合法序列。

~~感觉黄？~~

---

### 题解 2：题解：AT_agc055_a [AGC055A] ABC Identity

- 作者：Y0uS1r（UID 556914）
- 发布时间：2026-01-21 20:19
- 点赞：0
- 原文链接：https://www.luogu.com.cn/article/db8qddq6

先考虑当只有两种颜色时怎么做。把序列对半分，发现左边 $A$ 的个数等于右边 $B$ 的个数，所以直接先取左边所有 $A$ 和右边所有 $B$，再取左边所有 $B$ 和右边所有 $A$。

考虑推广，观察到 $3!=6$。将这个序列三等分，枚举这 6 种排列（假设为 $A,B,C$），取前 $N$ 个中尽可能多的 $A$，中间 $N$ 个中取 $B$，后面 $N$ 个中取 $C$。这样每次都会选出 $\min(x_A,y_B,z_C)$ 个数，其中 $x_A$ 表示前 $N$ 个数中 $A$ 的个数。

这样一定能把序列取完。
```cpp
#include <bits/stdc++.h>
using namespace std;
const int N = 6e5 + 5;
int n, ans[N], cnt[3][N], p[3]; string s; set <int> loc[3];
int main() {
    cin >> n >> s; s = '@' + s;
    for(int i = 1; i <= 3 * n; i++) loc[s[i]-'A'].insert(i);
    for(int i = 0; i < 3; i++) p[i] = i; int tot = 0;
    do {
        tot++;
        for(int i = 1; i <= 3 * n; i++) for(int j = 0; j < 3; j++) cnt[j][i] = cnt[j][i-1] + (s[i] - 'A' == j);
        int i, num = 0, loc; for(i = n; i >= 1; i--) {
            if(s[i] != 'A' + p[0]) continue ;
            num = cnt[p[0]][i]; if(!num) break;
            if(cnt[p[1]][2*n] < cnt[p[1]][n] + num) continue ;
            loc = lower_bound(cnt[p[1]] + 1, cnt[p[1]] + 3 * n + 1, cnt[p[1]][n] + num) - cnt[p[1]];
            if(loc > 2 * n) continue ;
            if(cnt[p[2]][3*n] >= cnt[p[2]][2*n] + num) break;
        }
        if(!i) continue ;
        for(int j = 1, sum = 0; j <= i && sum < num; j++) if(s[j] == 'A' + p[0]) ans[j] = tot, s[j] = ' ', sum++;
        for(int j = n + 1, sum = 0; j <= loc && sum <= num; j++) if(s[j] == 'A' + p[1]) ans[j] = tot, s[j] = ' ', sum++;
        for(int j = 2 * n + 1, sum = 0; j <= 3 * n && sum < num; j++) if(s[j] == 'A' + p[2]) ans[j] = tot, s[j] = ' ', sum++;
    } while(next_permutation(p, p + 3));
    for(int i = 1; i <= 3 * n; i++) cout << ans[i];
    return 0;
}
```

---

### 题解 3：AGC055A

- 作者：MurataHimeko（UID 450290）
- 发布时间：2023-07-07 10:11
- 点赞：0
- 原文链接：https://www.luogu.com.cn/article/2f9a6q26

"最多划分为 $6$ 个子序列。"

我们注意到 $6=3!$。

那么思路就是枚举 $ABC$ 三个字母的所有顺序，然后做。

更进一步的，我们将序列划分为 $[1,n], [n+1, 2n], [2n+1, 3n]$。

然后去枚举 $6$ 种排列，分别在三段里取字母。能取的个数是各个字母在各自段里出现次数的最小值。

最后一定可以不重不漏划分完。

代码：

```cpp
const int N = 2e5 + 5;
int a[N*3], ans[N*3];
char s[N*3];
int n, lc;
int num[3][3];
int b[7][3];

void upd (int id, int lim) {
    ++lc;
    rep(k, 0, 2) {
        int now = lim;
        rep(i, k*n+1, (k+1)*n) {
            if(!now) break;
            if(!ans[i] && a[i] == b[id][k]) {
                ans[i] = lc;
                --now;
            }
        }
    }
}

int main () {
    scanf("%d %s", &n, s + 1);
    re(i, n*3) a[i] = s[i] - 'A';
    rep(k, 0, 2) {
        rep(i, k*n+1, (k+1)*n) {
            ++num[k][a[i]];
        }
    } 
    b[1][0] = 0, b[1][1] = 1, b[1][2] = 2;
    b[2][0] = 0, b[2][1] = 2, b[2][2] = 1;
    b[3][0] = 1, b[3][1] = 0, b[3][2] = 2;
    b[4][0] = 1, b[4][1] = 2, b[4][2] = 0;
    b[5][0] = 2, b[5][1] = 1, b[5][2] = 0;
    b[6][0] = 2, b[6][1] = 0, b[6][2] = 1;
    re(i, 6) {
        int res = min({num[0][b[i][0]], num[1][b[i][1]], num[2][b[i][2]]});
        if(res) upd(i, res);
        num[0][b[i][0]] -= res;
        num[1][b[i][1]] -= res;
        num[2][b[i][2]] -= res;
    }
    re(i, n*3) io << ans[i];
}
```

---

### 题解 4：[AGC055A] ABC Identity 题解

- 作者：hfjh（UID 251449）
- 发布时间：2023-06-10 17:18
- 点赞：0
- 原文链接：https://www.luogu.com.cn/article/nu9w9y79

# [AGC055A] ABC Identity 题解

## 题目描述

给定长度为 $3n (1 \le n \le 2 \times 10^5)$ 的序列，其中字母 A,B,C 各有 $n$ 个。

一个合法序列 $T$ 满足以下条件：

- 其长度为 $3k (1 \le k \le n)$。

- $T_1 = T_2 = \cdots = T_k$
- $T_{k + 1} = T_{k + 2} = \cdots = T_{2k}$
- $T_{2k + 1} = T_{2k + 2} = \cdots = T_{3k}$
- $T_1, T_{k + 1}, T_{2k + 1}$ 互不相同。
  
  求一个把这个序列分成**不多于** $6$ 个合法的序列的方案。
  
  可以证明，一定存在一种**合法**的划分。

## 解析

将序列分成**等长**的 3 段，分别为：
$[1,n],[n +1,2n],[2n+1,3n]$。

用桶来记录每一段 A,B,C 个数，那么一共就有 9 个桶，分别记作：`A_1,B_1,C_1,A_2,B_2,C_2,A_3,B_3,C_3`

枚举 6 种排列 $\texttt{ABC,ACB,BAC,BCA,CAB,CBA}$。

等长的 3 段中，第 $i$ 段取当前排列的第 $i$ 个字母。

具体的，假如当然枚举到 ABC，我们在 $[1,n]$ 中取 A，在 $[n + 1,2n]$ 中取 B，在 $[2n + 1,3n]$ 中取 C。

贪心得取，取尽量多，也就是三个桶取最小值记作  `mi`。

然后在 $[1,n]$ 中选 `mi` 个 A 标记成 1，在 $[n + 1,2n]$ 中选 `mi` 个 B 标记成 1，然后在 $[2n + 1,3n]$ 中选 `mi` 个 C 标记成 1。

>标记成 1 是因为当前枚举的排列是第 1 种。

因为只有 6 种排列，显然枚举完以后序列所有字母会被选完。


## 代码
```cpp
#include<bits/stdc++.h>
using namespace std;
const int N = 6e5 + 9;
int n,l,r,mid,ans[N];
char a[N],ck[7][4]={{'0','0','0'},
{'A','B','C'},{'A','C','B'},
{'B','A','C'},{'B','C','A'},
{'C','A','B'},{'C','B','A'}};
int t[4][4];
void input(){
	cin>>n>>a + 1;
	for(int i = 0; i <= 2; ++i){
		for(int j = i * n + 1; j <= (i + 1) * n; ++j){
			++t[i][a[j] - 'A']; 
		}
	}
}
void cg(int num, int cd){
	for(int i = 0; i <= 2; ++i){
		int now = num;
		for(int j = i * n + 1; j <= (i + 1) * n && now; ++j){
			if(ck[cd][i] == a[j] && (!ans[j]))
				ans[j] = cd, --now;
		}
	}
}
void op(){
	for(int i = 1; i <= 6; ++i){
		int num = min(t[0][ck[i][0] - 'A'], min(t[1][ck[i][1] - 'A'], t[2][ck[i][2] - 'A']));
		cg(num, i);
		t[0][ck[i][0] - 'A'] -= num;
		t[1][ck[i][1] - 'A'] -= num;
		t[2][ck[i][2] - 'A'] -= num;
	}
}
int main(){
	cin.tie(0)->sync_with_stdio(0);
	input();
	op();
	for(int i = 1; i <= 3 * n; ++i)
		cout<<ans[i];
}
```

---

