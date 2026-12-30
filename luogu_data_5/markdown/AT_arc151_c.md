# AT_arc151_c [ARC151C] 01 Game

- 难度：提高+/省选−（difficulty=5）
- 提供者：洛谷
- 时间限制：2000 ms
- 内存限制：1048576 KB
- 题目链接：https://www.luogu.com.cn/problem/AT_arc151_c

## 题目描述

有 $N$ 个格子，分别为格子 $1$、格子 $2$、$\ldots$、格子 $N$，对于 $i = 1, 2, \ldots, N-1$，格子 $i$ 和格子 $i+1$ 是相邻的。

开始时，有 $M$ 个格子上写有 $0$ 或 $1$。具体来说，对于 $i = 1, 2, \ldots, M$，格子 $X_i$ 上写有 $Y_i$。其余 $N-M$ 个格子上没有写任何数字。

高桥君和青木君两人进行对战游戏。高桥君先手，两人轮流进行如下操作：

- 选择一个尚未写数字的格子，在该格子上写上 $0$ 或 $1$。但写入后，不能出现某两个相邻的格子上写有相同的数字。

无法进行操作的一方判负，未判负的一方获胜。

请判断在双方都采取最优策略的情况下，谁会获胜。

## 输入格式

输入以如下格式从标准输入读入。

> $N$ $M$ $X_1$ $Y_1$ $X_2$ $Y_2$ $\vdots$ $X_M$ $Y_M$

## 输出格式

如果高桥君获胜，输出 `Takahashi`；如果青木君获胜，输出 `Aoki`。

## 样例

### 样例输入 #1

```text
7 2
2 0
4 1
```

### 样例输出 #1

```text
Takahashi
```

### 样例输入 #2

```text
3 3
1 1
2 0
3 1
```

### 样例输出 #2

```text
Aoki
```

### 样例输入 #3

```text
1000000000000000000 0
```

### 样例输出 #3

```text
Aoki
```

## 提示

## 限制条件

- $1 \leq N \leq 10^{18}$
- $0 \leq M \leq \min\lbrace N, 2 \times 10^5 \rbrace$
- $1 \leq X_1 < X_2 < \cdots < X_M \leq N$
- $Y_i \in \lbrace 0, 1 \rbrace$
- 若 $X_i + 1 = X_{i+1}$，则 $Y_i \neq Y_{i+1}$
- 输入均为整数

## 样例解释 1

下面给出游戏进行的一种可能情况。
1. 高桥君在格子 $6$ 上写入 $0$。
2. 青木君在格子 $1$ 上写入 $1$。
3. 高桥君在格子 $7$ 上写入 $1$。
此后，青木君无法在任何格子上写入 $0$ 或 $1$，因此高桥君获胜。

## 样例解释 2

游戏开始时，所有格子上都已经写有 $0$ 或 $1$，因此先手的高桥君无法行动，青木君获胜。

由 ChatGPT 4.1 翻译

## 题解（共 5 篇，已抓取 5 篇）

### 题解 1：题解 ARC151C 【01 Game】

- 作者：Leasier（UID 201007）
- 发布时间：2022-10-17 20:05
- 点赞：8
- 原文链接：https://www.luogu.com.cn/article/bxqoeq4n

显然可以把原问题分成若干没填的连续段来考虑，最后把它们的 SG 函数 xor 起来即可。

现在我们来讨论每一段的情况（长为 $len$），下文中设 $SG_{1/2/3/4}(len)$ 为长度为 $len$ 时，下列四种情况分别的 SG 函数。

- 没有左右边界：$SG_1(len) = len \bmod 2$。

- 只有一个边界：$SG_2(len) = len$。

- 两个边界处固定的数相同：$SG_3(len) = 1$。

- 两个边界处固定的数相不同：$SG_4(len) = 0$。

证明：首先我们有：

- $SG_1(0) = SG_2(0) = SG_4(0) = 0$，$SG_3(0) = 1$。

- $\forall len \geq 1, SG_1(len) = \operatorname{mex}_{i = 1}^{len} (SG_2(i - 1) \operatorname{xor} SG_2(len - i))$。

- $\forall len \geq 1, SG_2(len) = \operatorname{mex}_{i = 1}^{len} \operatorname{mex}(SG_2(i - 1) \operatorname{xor} SG_3(len - i), SG_2(i - 1) \operatorname{xor} SG_4(len - i))$。

- $\forall len \geq 1, SG_3(len) = \operatorname{mex}_{i = 1}^{len} \operatorname{mex}(SG_3(i - 1) \operatorname{xor} SG_3(len - i), SG_4(i - 1) \operatorname{xor} SG_4(len - i))$。

- $\forall len \geq 1, SG_4(len) = \operatorname{mex}_{i = 1}^{len} \operatorname{mex}(SG_3(i - 1) \operatorname{xor} SG_4(len - i), SG_4(i - 1) \operatorname{xor} SG_3(len - i))$。

随后不难归纳证明。

直接求出整体的 SG 函数并判断即可。

代码：
```cpp
#include <stdio.h>

typedef long long ll;

int y[200007];
ll x[200007];

int main(){
	int m;
	ll n, sg = 0;
	scanf("%lld %d", &n, &m);
	x[0] = 0;
	x[m + 1] = n + 1;
	for (int i = 1; i <= m; i++){
		scanf("%lld %d", &x[i], &y[i]);
	}
	for (int i = 0; i <= m; i++){
		ll len = x[i + 1] - x[i] - 1;
		if (i == 0 && i == m){
			sg ^= len % 2;
		} else if (i == 0 || i == m){
			sg ^= len;
		} else if (y[i] == y[i + 1]){
			sg ^= 1;
		}
	}
	if (sg != 0){
		printf("Takahashi");
	} else {
		printf("Aoki");
	}
	return 0;
}
```

---

### 题解 2：[ARC151C] 01 Game 题解

- 作者：qzhwlzy（UID 294382）
- 发布时间：2023-03-07 20:33
- 点赞：2
- 原文链接：https://www.luogu.com.cn/article/36k2xy7i

## 题目大意

有 $n$ 个格子，第 $i$ 与 $i+1$ 相邻。初始 $m$ 个格子里有 `0` 或 `1`，Takahashi 和 Aoki 轮流在没数字的格子里填 `0` 或 `1`，要保证相邻格子的数字不同，求谁赢。

## 思路

发现整个游戏被若干已存在的棋子分割成为若干个子游戏，考虑分别计算子游戏的 SG 值并计算异或和。

一个子游戏有且仅有四种情况。分别设 $f_1(n),f_2(n),f_3(n),f_4(n)$ 表示长度为 $n$ 的两端都没有、只有一端有、两端相同和两端不同的子游戏，则（注意 $f_3(0)$ 无意义，$\oplus$ 表示异或运算）：

$$
\begin{cases}
f_1(n) = \operatorname{mex}_{i=1}^n(f_2(i-1)\oplus f_2(n-i))\\
f_2(n) = \operatorname{mex}_{i=1}^n(f_2(i-1)\oplus f_3(n-i),f_2(i-1)\oplus f_4(n-i))\\
f_3(n) = \operatorname{mex}_{i=1}^n(f_3(i-1)\oplus f_3(n-i),f_4(i-1)\oplus f_4(n-i))\\
f_4(n) = \operatorname{mex}_{i=1}^n(f_3(i-1)\oplus f_4(n-i),f_4(i-1)\oplus f_3(n-i))\\
\end{cases}
$$

打表：

![](https://cdn.luogu.com.cn/upload/image_hosting/anzm61sl.png)

得到：$\begin{cases}f_1(n) = n\bmod 2\\f_2(n) = n\\f_3(n) = 1\\f_4(n) = 0\end{cases}$。考虑用归纳法证明：显然 $n = 0,1$ 时成立。假如 $0\sim n-1$ 时均成立，那么：

- 对于 $f_1(n) = \operatorname{mex}_{i=1}^n((i-1)\oplus(n-i))$：
在 $n$ 为奇数时，存在 $i = \dfrac{n+1}{2}$ 使得 $(i-1)\oplus(n-i) = \dfrac{n-1}{2}\oplus\dfrac{n-1}{2} = 0$，且不存在 $i$ 使得 $(i-1)\oplus(n-i) = 1$（假设存在，有 $\begin{cases}(i-1) + (n-i) = n-1\\(i-1)\oplus(n-i) = 1\end{cases}$，得到 $n-1$ 为奇数，矛盾），故此时 $f_1(n) = 1$；
在 $n$ 为偶数时，同理不存在 $i$ 使得$(i-1)\oplus(n-i) = 0$（假设存在，有 $\begin{cases}(i-1) + (n-i) = n-1\\(i-1)\oplus(n-i) = 0\end{cases}$，得到 $n-1$ 为偶数，矛盾），故此时 $f_1(n) = 0$。
- 对于 $f_2(n) = \operatorname{mex}_{i=1}^n((i-1)\oplus 1,(i-1)\oplus 0)$：
后者刚好取遍 $0\sim n-1$，又因为前者不可能等于 $n$（只有 $n$ 为奇数且 $i=n$ 时会等于，但是此时 $f_3(n-i)$ 无意义），所以 $f_2(n) = n$。
- 对于 $f_3(n) = \operatorname{mex}_{i=1}^n(1\oplus 1,0\oplus 0) = 1$；
- 对于 $f_4(n) = \operatorname{mex}_{i=1}^n(1\oplus 0,0\oplus 1) = 0$。

得证。

```cpp
#include<iostream>
#include<cstdio>
#define ll long long
using namespace std;
ll n,m,pos,col,lascol,sgs;
int main(){
    scanf("%lld%lld",&n,&m);
    if(m==0){if(n&1) printf("Takahashi"); else printf("Aoki"); return 0;} // 特判 m=0 的情况 
    for(int i=1;i<=m;i++){
        scanf("%lld%lld",&pos,&col);
        if(i==1) sgs=pos-1; else sgs^=(col==lascol);
        if(i==m) sgs^=n-pos; lascol=col; // 首尾两段的 SG 为长度，中间的为两端点是否相同 
    } if(sgs==0) printf("Aoki"); else printf("Takahashi");
    return 0;
}
```

---

### 题解 3：目を丸くした僕がそう聞いたから

- 作者：Loop1st（UID 766517）
- 发布时间：2026-07-05 22:03
- 点赞：1
- 原文链接：https://www.luogu.com.cn/article/km8xemsu

考虑对每个连续段求 sg 值。对于长度为 $len$ 的段，考虑 $sg_{1/2/3/4}(len)$ 分别表示没有左右边界/只有一个边界/左右边界两个数相同/左右边界两个数不同时的 sg 值。

我们有 $sg_{1/2/4}(0)=0$，$sg_3(0)$ 是不存在的状态。

根据定义可以得到递推式：
$$sg_1(n)=\operatorname{mex}\{sg_2(i-1)\oplus sg_2(n-i)\mid i\in[1,n]\}$$
$$sg_2(n)=\operatorname{mex}(\{sg_2(i-1)\oplus sg_3(n-i)\mid i\in[1,n)\}\cup\{sg_2(i-1)\oplus sg_4(n-i)\mid i\in[1,n]\})$$
$$sg_3(n)=\operatorname{mex}(\{sg_3(i-1)\oplus sg_3(n-i)\mid i\in(1,n)\}\cup\{sg_4(i-1)\oplus sg_4(n-i)\mid i\in[1,n]\})$$
$$sg_4(n)=\operatorname{mex}(\{sg_3(i-1)\oplus sg_4(n-i)\mid i\in(1,n]\}\cup\{sg_4(i-1)\oplus sg_3(n-i)\mid i\in[1,n)\})$$
打表或归纳易证
$$sg_1(n)=n\bmod 2,sg_2(n)=n,sg_3(n)=1(n\neq0),sg_4(n)=0$$
时间复杂度 $\mathcal{O}(n)$。
```cpp
namespace Loop1st {
ll n, m, sg;
void Main() {
    cin >> n >> m;
    if (!m) sg = n & 1;
    for (int i = 1, lx = 0, ly = 0; i <= m; i++) {
        ll x, y; cin >> x >> y;
        if (i == 1) {
            sg ^= x - 1;
        } else if (x != lx + 1 && y == ly) sg ^= 1;
        if (i == m) sg ^= n - x;
        lx = x; ly = y;
    }
    cout << (sg ? "Takahashi\n" : "Aoki\n");
}

}
```

---

### 题解 4：题解：AT_arc151_c [ARC151C] 01 Game

- 作者：WASETL（UID 1367045）
- 发布时间：2026-03-15 21:34
- 点赞：1
- 原文链接：https://www.luogu.com.cn/article/dq8j34n6

易得，整个游戏，也就是一张纸条，可以被填了数字的格子分割成很多个子游戏。这些子游戏都是没有填任何数字的小段。区别就是其两端的情况。这启发我们尝试将 $SG$ 函数打表来找规律。

每个小段分四种情况。设 $SG(n, 1)$ 表示长度为 $n$，且两端都没有数字的段。$SG(n, 2)$ 表示长度为 $n$，且有一端没有数字的情况。$SG(n, 3)$ 表示长度为 $n$，且两端的数字相等的情况。$SG(n, 4)$ 表示长度为 $n$, 且两端的数字不相等的情况。首先我们可以列出 $n = 0$ 的情况。
$$
SG(0, 1) = SG(0, 2) = SG(0, 4) = 0, SG(0, 3) = 1
$$

这里 $SG(0, 3)$ 是不存在的，所以就看做先手胜。

根据定义，可以求解 $n \geq 1$ 的式子。

$$
SG(n, 1) = \mathrm{mex}_{i = 1}^n \{SG(i - 1, 2) \ \mathrm{xor} \ SG(n - i, 2)\}
$$
$$
SG(n, 2) = \mathrm{mex}_{i = 1}^n \{\mathrm{mex} \{ SG(i - 1, 2) \ \mathrm{xor} \ SG(n - i, 3), SG(i - 1, 2) \ \mathrm{xor} \ SG(n - i, 4)\}\}
$$
$$
SG(n, 3) = \mathrm{mex}_{i = 1}^n \{\mathrm{mex} \{SG(i - 1, 3) \ \mathrm{xor} \ SG(n - i, 3), SG(i - 1, 4) \ \mathrm{xor} \ SG(n - i, 4)\}\}
$$
$$
SG(n, 4) = \mathrm{mex}_{i = 1}^n \{\mathrm{mex} \{SG(i - 1, 3) \ \mathrm{xor} \ SG(n - i, 4), SG(i - 1, 4) \ \mathrm{xor} \ SG(n - i, 3)\}\}
$$

打表，发现如下规律。

$$
SG(n, 1) = n \ \mathrm {mod} \ 2
$$
$$
SG(n, 2) = n
$$
$$
SG(n, 3) = 1
$$
$$
SG(n, 4) = 0
$$

把所有段异或起来即可。

```cpp
#include <bits/stdc++.h>
#define int long long
using namespace std;
const int N = 2e5 + 7;
int n, m, x[N], y[N];
signed main() {
    ios :: sync_with_stdio(false);
    cin.tie(0), cout.tie(0);
    cin >> n >> m;
    x[m + 1] = n + 1; 
    for(int i = 1; i <= m; i ++) 
        cin >> x[i] >> y[i];
    int sum = 0;
    for(int i = 0; i <= m; i ++) {
        int val = x[i + 1] - x[i] - 1;
        if(i == 0 && i == m) sum ^= val & 1;
        else if(i == 0 || i == m) sum ^= val;
        else if(y[i] == y[i + 1]) sum ^= 1; 
    }
    cout << (sum ? "Takahashi" : "Aoki");
    return 0;
}
```

---

### 题解 5：ARC151C 01 Game

- 作者：binbin_200811（UID 539280）
- 发布时间：2024-01-13 22:51
- 点赞：0
- 原文链接：https://www.luogu.com.cn/article/h6a7kov3

# ARC151C 01 Game

题目链接：[ARC151C 01 Game](https://www.luogu.com.cn/problem/AT_arc151_c)

$SG$ 函数好题。

#### 思路

考虑把原问题分成多个区间的不同问题，求 $SG$ 在异或起来。

设：
1.$SG_1(len)$ 长度为 $len$，边界没有数字。

2.$SG_2(len)$ 长度为 $len$，只有一个边界有数字。

3.$SG_3(len)$ 长度为 $len$，两个边界都有相同数字。

4.$SG_4(len)$ 长度为 $len$，两个边界都有不同数字。

初始有 $SG_1(0)=SG_2(0)=SG_4(0)=0,SG_3(0)=1$。

因为 $SG_3(0)$ 不存在，所以看做先手胜。

考虑枚举选择的点 $i$，有：

$$
SG_1(len)=\operatorname{mex}_{i=1}^{len}(SG_2(i-1) \oplus SG_2(len-i))
$$

$$
SG_2(len)=\operatorname{mex}_{i=1}^{len}\operatorname{mex}(SG_2(i-1) \oplus SG_3(len-i),SG_2(i-1) \oplus SG_4(len-i))
$$

$$
SG_3(len)=\operatorname{mex}_{i=1}^{len}\operatorname{mex}(SG_3(i-1)\oplus SG_3(len-i),SG_4(i-1) \oplus SG_4(len-i))
$$

$$
SG_4(len)=\operatorname{mex}_{i=1}^{len}\operatorname{mex}(SG_3(i-1)\oplus SG_4(len-i),SG_4(i-1) \oplus SG_3(len-i))
$$

然后我们通过打表发现：
$$
SG_1(len)=len\mod 2
$$

$$
SG_2(len)=len
$$

$$
SG_3(len)=1
$$

$$
SG_4(len)=0
$$

这个可以也可以通过上述方程归纳证明。

#### CODE

```cpp
#include<bits/stdc++.h>
using namespace std;

#define ll long long

const int maxn=2e5+5;

ll n;
ll x[maxn];

int m;
int y[maxn];

int main()
{
    scanf("%lld%d",&n,&m);
    for(int i=1;i<=m;i++) scanf("%lld%d",&x[i],&y[i]);
    x[0]=0,x[m+1]=n+1;
    ll sg=0;
    for(int i=0;i<=m;i++)
    {
        ll len=x[i+1]-x[i]-1;
        if(i==0&&i==m) sg^=(len&1);
        else if(i==0||i==m) sg^=len;
        else if(y[i]==y[i+1]) sg^=1;
    }
    if(sg) printf("Takahashi");
    else printf("Aoki");
}
```

---

