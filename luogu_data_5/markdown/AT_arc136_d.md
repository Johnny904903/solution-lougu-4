# AT_arc136_d [ARC136D] Without Carry

- 难度：提高+/省选−（difficulty=5）
- 标签：动态规划 DP, 前缀和
- 提供者：洛谷
- 时间限制：4000 ms
- 内存限制：1048576 KB
- 题目链接：https://www.luogu.com.cn/problem/AT_arc136_d

## 题目描述

给定一个长度为 $N$ 的整数序列 $A=(A_1,A_2,\cdots,A_N)$。

请你计算有多少对整数 $(i,j)$（$1 \leq i < j \leq N$），使得在用竖式计算 $A_i+A_j$ 时不会发生进位。

## 输入格式

输入以以下格式从标准输入中给出。

> $N$ $A_1$ $A_2$ $\cdots$ $A_N$

## 输出格式

请输出答案。

## 样例

### 样例输入 #1

```text
4
4 8 12 90
```

### 样例输出 #1

```text
3
```

### 样例输入 #2

```text
20
313923 246114 271842 371982 284858 10674 532090 593483 185123 364245 665161 241644 604914 645577 410849 387586 732231 952593 249651 36908
```

### 样例输出 #2

```text
6
```

### 样例输入 #3

```text
5
1 1 1 1 1
```

### 样例输出 #3

```text
10
```

## 提示

## 限制条件

- $2 \leq N \leq 10^6$
- $0 \leq A_i \leq 10^6-1$
- 输入的所有值均为整数

## 样例解释 1

需要统计的 $(i,j)$ 共有 $3$ 个，分别是 $(1,3),(1,4),(2,4)$。例如，$A_1+A_3=4+12$ 在计算时不会发生进位，因此 $(i,j)=(1,3)$ 满足条件。反之，$A_3+A_4=12+90$ 在计算时会发生进位，因此 $(i,j)=(3,4)$ 不满足条件。

由 ChatGPT 4.1 翻译

## 题解（共 11 篇，已抓取 11 篇）

### 题解 1：题解：AT_arc136_d [ARC136D] Without Carry

- 作者：Eternatis（UID 281499）
- 发布时间：2024-10-10 09:43
- 点赞：7
- 原文链接：https://www.luogu.com.cn/article/jxkarz6l

超级暴力大王。

考虑暴力怎么做，我们从左往右加数，并查询与当前数相加合法的数字个数，设 $f_i$ 为与 $i$ 相加合法的数字个数，加数时暴力更新 $f$，复杂度 $O(nV)$。

考虑平衡复杂度，设 $g_{a,b}$ 为前三位为 $a$，后三位与 $b$ 相加合法的数字个数，加数时枚举后三位，查询时枚举前三位，复杂度 $O(n\sqrt{V})$，因为常数很小并且大部分时候跑不满，可以轻松跑进一秒以内。

[submission](https://atcoder.jp/contests/arc136/submissions/58604453)

---

### 题解 2：题解：AT_arc136_d [ARC136D] Without Carry

- 作者：_ChiFAN_（UID 520748）
- 发布时间：2024-09-07 15:49
- 点赞：5
- 原文链接：https://www.luogu.com.cn/article/hj6x72ss

考虑对于一个数 $x$ 能与其相加满足不进位的数 $y$，所应该满足的条件应该是两个数每一位之和不超过 $9$，那么我们可以考虑对桶数组在 $10$ 进制下的高维前缀和数组处理出来，然后枚举 $x$ 计算合法的 $y$ 数量，减去 $x$ 与 $x$ 自己匹配的数量再除以 $2$ 即可。


```cpp
#include<bits/stdc++.h>
using namespace std;
#define int long long
//#define lowbit(x) (x&(-x))
//#define bp push_back
//#define sz size
//#define cl clear
const int maxn = 1e6+114;
int a[maxn],pre[maxn],n;
int ans;
int f[6]={1,10,100,1000,10000,100000};
signed main(){
	cin>>n;
	for(int i=1;i<=n;i++){
		cin>>a[i];
		pre[a[i]]++;
		bool flag=true;
		for(int j=0;j<6;j++){
			if(a[i]/f[j]%10>=5) flag=false; 
		}
		if(flag==true) ans--;
	}
	for(int i=0;i<6;i++){
		for(int j=0;j<1000000;j++){
			if(j/f[i]%10!=0) pre[j]+=pre[j-f[i]];
		}
	}
	for(int i=1;i<=n;i++){
		ans+=pre[999999-a[i]];
	}
	cout<<ans/2<<'\n';
	return 0;
}
```

---

### 题解 3：题解：AT_arc136_d [ARC136D] Without Carry / ARIS0_0 - 18

- 作者：小屹0_0（UID 1387277）
- 发布时间：2026-04-26 20:18
- 点赞：3
- 原文链接：https://www.luogu.com.cn/article/2v0bvn00

## 前言

别样的重题错题不可做题板子题大赛，鉴定该题属于板子题。

好整齐得到带代码。

## 思路

首先设每个数的个位十位百味千位万位十万位百万位分别是 $x_{i,1} \sim x_{i,6}$，然后条件等价于 $\forall k \in [1, 6], x_{i,k} + x_{j,k} < 10$。

核心肯定在于后面这个式子，我们大力转化，也就是说 $x_{i,k} + x_{j,k} \leq 9$ 等价于 $x_{i, k} \leq 9 - x_{j, k}$。

然后你发现只需要 $i$ 的所有位数都小于九减 $j$ 的对应位。

这就是一个高维前缀和板子了，注意减去自己和自己然后除以二。

## code

```cpp
#include <bits/stdc++.h>
using namespace std;

#define int long long
#define pii pair<int, int>
#define piii pair<pii, int>
#define fi first
#define se second
const int N = 1e6 + 5;

namespace ARIS0_0{
	int n, a[N], pre[10][10][10][10][10][10];
	
	void init(){
	}
	void solve(){
		cin >> n;
		for (int i = 1; i <= n; i ++ ){
			cin >> a[i];
			pre[a[i] % 10][a[i] / 10 % 10][a[i] / 100 % 10][a[i] / 1000 % 10][a[i] / 10000 % 10][a[i] / 100000 % 10] ++;
		}
		for (int i = 1; i < 10; i ++ )
			for (int j = 0; j < 10; j ++ )
				for (int k = 0; k < 10; k ++ )
					for (int l = 0; l < 10; l ++ )
						for (int m = 0; m < 10; m ++ )
							for (int n = 0; n < 10; n ++ )
								pre[i][j][k][l][m][n] += pre[i - 1][j][k][l][m][n];
		for (int i = 0; i < 10; i ++ )
			for (int j = 1; j < 10; j ++ )
				for (int k = 0; k < 10; k ++ )
					for (int l = 0; l < 10; l ++ )
						for (int m = 0; m < 10; m ++ )
							for (int n = 0; n < 10; n ++ )
								pre[i][j][k][l][m][n] += pre[i][j - 1][k][l][m][n];
		for (int i = 0; i < 10; i ++ )
			for (int j = 0; j < 10; j ++ )
				for (int k = 1; k < 10; k ++ )
					for (int l = 0; l < 10; l ++ )
						for (int m = 0; m < 10; m ++ )
							for (int n = 0; n < 10; n ++ )
								pre[i][j][k][l][m][n] += pre[i][j][k - 1][l][m][n];
		for (int i = 0; i < 10; i ++ )
			for (int j = 0; j < 10; j ++ )
				for (int k = 0; k < 10; k ++ )
					for (int l = 1; l < 10; l ++ )
						for (int m = 0; m < 10; m ++ )
							for (int n = 0; n < 10; n ++ )
								pre[i][j][k][l][m][n] += pre[i][j][k][l - 1][m][n];
		for (int i = 0; i < 10; i ++ )
			for (int j = 0; j < 10; j ++ )
				for (int k = 0; k < 10; k ++ )
					for (int l = 0; l < 10; l ++ )
						for (int m = 1; m < 10; m ++ )
							for (int n = 0; n < 10; n ++ )
								pre[i][j][k][l][m][n] += pre[i][j][k][l][m - 1][n];
		for (int i = 0; i < 10; i ++ )
			for (int j = 0; j < 10; j ++ )
				for (int k = 0; k < 10; k ++ )
					for (int l = 0; l < 10; l ++ )
						for (int m = 0; m < 10; m ++ )
							for (int n = 1; n < 10; n ++ )
								pre[i][j][k][l][m][n] += pre[i][j][k][l][m][n - 1];
		int ans = 0;
		for (int i = 1; i <= n; i ++ )
			ans += pre[9 - a[i] % 10][9 - a[i] / 10 % 10][9 - a[i] / 100 % 10][9 - a[i] / 1000 % 10][9 - a[i] / 10000 % 10][9 - a[i] / 100000 % 10];
		for (int i = 1; i <= n; i ++ )
			if (max({a[i] % 10, a[i] / 10 % 10, a[i] / 100 % 10, a[i] / 1000 % 10, a[i] / 10000 % 10, a[i] / 100000 % 10}) <= 4)
				ans --;
		ans /= 2;
		cout << ans << "\n";
	}
	void single(){ init(), solve(); }
	void multi(){ init(); int T; cin >> T; while (T -- ) solve(); }
	void idmulti(){ init(); int id, T; cin >> id >> T; while (T -- ) solve(); }
};

signed main(){
	ios::sync_with_stdio(0); cin.tie(0); cout.tie(0);
	ARIS0_0::single();
}
// 你一定要回来看看啊。
// ARIS0_0 - 18
```

---

### 题解 4：题解：AT_arc136_d [ARC136D] Without Carry

- 作者：BFSDFS123（UID 358739）
- 发布时间：2024-10-11 21:26
- 点赞：2
- 原文链接：https://www.luogu.com.cn/article/s6y5mqh2

一个不需要太多脑子的做法。

我们称满足题目条件的两个数为“一对”。

定义 $p_{a_1,a_2,a_3,a_4,a_5,a_6}$ 为满足 $\forall 1\le i \le 6$，第 $i$ 位小于等于 $a_i$ 的数的个数。

如果两个数是“一对”（不妨设这两个数的每一位分别是 $p_i$ 与 $q_i$），那么有 $p_i+q_i \le 10$，即 $p_i + q_i < 9$，即 $p_i<9-q_i$。

依据以上结论，我们可以得到：对于一个六位分别为 $\{b_1,b_2,b_3,b_4,b_5,b_6\}$ 的数来说，能与它成为“一对”的数有 $p_{9-b_1,9-b_2,9-b_3,9-b_4,9-b_5,9-b_6}$ 个。

下一个问题是，如何计算前缀和？

对每位分别是 $\{c_1,c_2,c_3,c_4,c_5,c_6\}$ 的数，给 $p_{c_1,c_2,c_3,c_4,c_5,c_6}$ 加一。最后直接六次六层循环暴力。

> 如果需要求 $k$ 维前缀和，可通过 $k$ 次 $k$ 层循环求出。

```cpp
for(int i=1;i<=n;i++)
{
    int nums=0,x=Ar[i];
    vector<int> vc;
    while(nums<6)
    {
        nums++;
        vc.push_back(x%10);
        x/=10;
    }
    // cout<<vc[0]<<" "<<vc[1]<<" "<<vc[2]<<" "<<vc[3]<<" "<<vc[4]<<" "<<vc[5]<<endl;
    pre[vc[0]][vc[1]][vc[2]][vc[3]][vc[4]][vc[5]]++;
}
for(int a=0;a<=9;a++)
    for(int b=0;b<=9;b++)
        for(int c=0;c<=9;c++)
            for(int d=0;d<=9;d++)
                for(int e=0;e<=9;e++)
                    for(int f=0;f<=9;f++)
                        pre[a][b][c][d][e][f]+=(a==0?0:pre[a-1][b][c][d][e][f]);
for(int a=0;a<=9;a++)
    for(int b=0;b<=9;b++)
        for(int c=0;c<=9;c++)
            for(int d=0;d<=9;d++)
                for(int e=0;e<=9;e++)
                    for(int f=0;f<=9;f++)
                        pre[a][b][c][d][e][f]+=(b==0?0:pre[a][b-1][c][d][e][f]);
for(int a=0;a<=9;a++)
    for(int b=0;b<=9;b++)
        for(int c=0;c<=9;c++)
            for(int d=0;d<=9;d++)
                for(int e=0;e<=9;e++)
                    for(int f=0;f<=9;f++)
                        pre[a][b][c][d][e][f]+=(c==0?0:pre[a][b][c-1][d][e][f]);
for(int a=0;a<=9;a++)
    for(int b=0;b<=9;b++)
        for(int c=0;c<=9;c++)
            for(int d=0;d<=9;d++)
                for(int e=0;e<=9;e++)
                    for(int f=0;f<=9;f++)
                        pre[a][b][c][d][e][f]+=(d==0?0:pre[a][b][c][d-1][e][f]);
for(int a=0;a<=9;a++)
    for(int b=0;b<=9;b++)
        for(int c=0;c<=9;c++)
            for(int d=0;d<=9;d++)
                for(int e=0;e<=9;e++)
                    for(int f=0;f<=9;f++)
                        pre[a][b][c][d][e][f]+=(e==0?0:pre[a][b][c][d][e-1][f]);
for(int a=0;a<=9;a++)
    for(int b=0;b<=9;b++)
        for(int c=0;c<=9;c++)
            for(int d=0;d<=9;d++)
                for(int e=0;e<=9;e++)
                    for(int f=0;f<=9;f++)
                        pre[a][b][c][d][e][f]+=(f==0?0:pre[a][b][c][d][e][f-1]);
```

剩下的就非常好做了。[代码](https://atcoder.jp/contests/arc136/submissions/58647642)。

---

### 题解 5：dj

- 作者：Galois_Field_1048576（UID 360265）
- 发布时间：2022-12-09 19:54
- 点赞：4
- 原文链接：https://www.luogu.com.cn/article/e6whyth7

## 题目描述
给定一个长度为 $n$ 的数列 $S$，设 $A_{i,j}$ 代表 $S_i$ 十进制表示法中从右往左数第 $j$ 位的数，如果字符串长度 $<j$ 则 $A_{i,j} = 0$。

求满足 $\forall k \in [1, 7], A_{i, k} + A_{j, k} < 10$ 的二元数对 $(i, j)$ 的个数。
## 题解
首先本题要求 $6$ 位数。首先我们考虑 $1$ 位数的情况：  
求 $A_i + A_j < 10$ 的 $(i,j)$ 的个数。  
考虑锁定一个特定的 $i$，有：$A_i + A_j < 10 \iff A_j < 10 - A_i \iff A_j \le 9 - A_i$。于是考虑维护桶数组的前缀和。由于条件的对称性，我们得到了如下算法：

> 算法目的：求 $A_i + A_j < 10$ 的 $(i,j)$ 的个数。  
> 算法实现：  
> 1. 首先计算 $A$ 的桶数组 $B_i = \sum\limits_{j=1}^n [A_j = i]$。 
> 2. 枚举每一个 $i \in [1, n]$，检查是否 $A_i \leq 4$，如果有，则 $l \gets l + 1$。
> 3. 计算 $B$ 的前缀和数组 $C_i = \sum\limits_{j=1}^i B_j$。
> 4. 枚举每一个 $i \in [1, n]$，$a \gets a + C_{9-A_i}$
> 5. 输出 $\dfrac{a-l}{2}$。

考虑更高位数。我们需要快速求出满足如下条件的 $i$ 的数目：
$$\forall j \in [1, 7], A_{i,j} \le T_j$$
，其中 $T$ 数组给定。  
我们发现，这实际上是求一个高维桶数组的高维前缀和。考虑如下算法：
> 1. 将数组 $P$ 转化为一个 $\mathbb N^D \to \mathbb N$ 的形式，方便下列运算
> 2. 枚举 $d \in [1, D]$，其中 $D$ 为总维度数。
> 3. 枚举 $\overrightarrow v \in [1, n]^D$。设 $\overrightarrow {t_i} \in \{0,1\}$ 且 $\overrightarrow {t_i} = 1 \iff i = D$，则 $P'(\overrightarrow v + \overrightarrow t) = P'(\overrightarrow v) + P(\overrightarrow v + \overrightarrow t)$。
> 4. $P \gets P'$。

考虑归纳地证明正确性：
- $D = 1$ 时，可以发现：$\overrightarrow t = [1]$。于是可以发现显然返回的 $P$ 是原来的 $P$ 的前缀和。
- $D > 1$ 时，设我们已经求出了前 $D-1$ 维度的前缀和，即
$$P'(x_1, \dots, x_D) = \sum_{y_1 = 1}^{x_1} \sum_{y_2 = 1}^{x_2} \dots \sum_{y_{D-1} = 1}^{x_{D_1}} P(y_1, y_2, \dots, y_{D - 1}, x_D)$$
，则算法会得到
$$P''(x_1, \dots, x_D) = \sum_{y_D = 1}^{x_D} \sum_{y_1 = 1}^{x_1} \sum_{y_2 = 1}^{x_2} \dots \sum_{y_{D-1} = 1}^{x_{D_1}} P(y_1, y_2, \dots, y_{D - 1}, y_D)$$
，由于所有求和符号都是有限求和，所以可以交换。证毕。

于是我们得解。

[AT提交记录（PyPy3）](https://atcoder.jp/contests/arc136/submissions/33407271)

---

### 题解 6：题解：AT_arc136_d [ARC136D] Without Carry

- 作者：Hsl_Beat（UID 816987）
- 发布时间：2026-05-01 00:04
- 点赞：2
- 原文链接：https://www.luogu.com.cn/article/nm7vi0il

这能评蓝？

我们需要查询原数组里面有多少对数满足无法进位，首先把不到 $7$ 位的数高位全部补上 $0$，假设这个数的第 $k$ 位为 $a_{i, k}$，那么满足条件的数 $j$ 就必须满足所有的 $k$ 都 $a_{j, k} \leq 9 - a_{i, k}$。于是这题就转化成了一个前缀和问题，但是有 $7$ 维。

这里我选择了无脑写一个树状数组解决，时间复杂度 $O(n \times \log^7 10)$，发现 atcoder 神机 $4$ 秒轻轻松松就能过。

```cpp
#include<bits/stdc++.h>
using namespace std;
#define int long long
struct fenwick
{
    int bit[11][11][11][11][11][11][11];
    void init() {
        memset(bit, 0, sizeof(bit));
    }
    int lowbit(int x) {
        return x & (-x);
    }
    void update(vector<int> v, int k) {
        for (int i1 = v[0] + 1; i1 < 11; i1 += lowbit(i1)) {
            for (int i2 = v[1] + 1; i2 < 11; i2 += lowbit(i2)) {
                for (int i3 = v[2] + 1; i3 < 11; i3 += lowbit(i3)) {
                    for (int i4 = v[3] + 1; i4 < 11; i4 += lowbit(i4)) {
                        for (int i5 = v[4] + 1; i5 < 11; i5 += lowbit(i5)) {
                            for (int i6 = v[5] + 1; i6 < 11; i6 += lowbit(i6)) {
                                for (int i7 = v[6] + 1; i7 < 11; i7 += lowbit(i7)) {
                                    bit[i1][i2][i3][i4][i5][i6][i7] += k;
                                }
                            }
                        }
                    }
                }
            }
        }
    }
    int query(vector<int> v) {
        int res = 0;
        for (int i1 = v[0] + 1; i1 > 0; i1 -= lowbit(i1)) {
            for (int i2 = v[1] + 1; i2 > 0; i2 -= lowbit(i2)) {
                for (int i3 = v[2] + 1; i3 > 0; i3 -= lowbit(i3)) {
                    for (int i4 = v[3] + 1; i4 > 0; i4 -= lowbit(i4)) {
                        for (int i5 = v[4] + 1; i5 > 0; i5 -= lowbit(i5)) {
                            for (int i6 = v[5] + 1; i6 > 0; i6 -= lowbit(i6)) {
                                for (int i7 = v[6] + 1; i7 > 0; i7 -= lowbit(i7)) {
                                    res += bit[i1][i2][i3][i4][i5][i6][i7];
                                }
                            }
                        }
                    }
                }
            }
        }
        return res;
    }
};
signed main()
{
    int n;
    cin >> n;
    int ans = 0;
    fenwick bit;
    bit.init();
    for (int i = 0; i < n; i++) {
        int x;
        cin >> x;
        vector<int> v;
        int tp = x;
        for (int j = 0; j < 7; j++) {
            v.push_back(tp % 10);
            tp /= 10;
        }
        ans += bit.query({9 - v[0], 9 - v[1], 9 - v[2], 9 - v[3], 9 - v[4], 9 - v[5], 9 - v[6]});
        bit.update(v, 1);
    }
    cout << ans;
    return 0;
}
```

---

### 题解 7：题解：AT_arc136_d [ARC136D] Without Carry

- 作者：zhengpie（UID 677078）
- 发布时间：2026-09-15 17:12
- 点赞：0
- 原文链接：https://www.luogu.com.cn/article/rbtndsb8

超绝六维循环，展示暴力之美。

### 思路

首先考虑某一位不进位的条件是什么。显然，当 $a_{i,k} + a_{j,k} < 10$ 的时候不会发生进位（其中 $k$ 是这个数的第 $k$ 位）。

将这个条件转化，我们便得到新的条件：$a_{i,k} \leq 9 - a_{j,k}$。由于 $a_i < 10^6$，于是我们不妨把每个 $a_i$ 的数位都拆成独立的数 $a_{i,1},a_{i,2},a_{i,3},a_{i,4},a_{i,5},a_{i,6}$。

然后，我们再开一个数组 $d_{i,j,k,l,m,n}$，表示满足 $a_{g,1} \leq i,a_{g,2} \leq j,a_{g,3} \leq k,a_{g,4} \leq l,a_{g,5} \leq m,a_{g,6} \leq n$ 的 $a_g$ 的个数。这个数组显然是可以用高维前缀和计算的。

那么答案便呼之欲出了，对于每个 $a_i$，能与它匹配的数的数量显然是 $d_{9 - a_{i,1},9 - a_{i,2},9 - a_{i,3},9 - a_{i,4},9 - a_{i,5},9 - a_{i,6}}$。对所有 $a_i$ 扫一遍然后求和即可。

注意：若 $a_i + a_i$ 不会发生进位，求和的时候要把这一种可能减掉。然后若扫到 $i$ 的时候 $a_i + a_j$  不会进位，同样的扫到 $j$ 的时候 $a_i + a_j$  也不会进位，因此最终答案要除以二。

### 代码

```cpp

#include<bits/stdc++.h>
using namespace std;
#define int long long
#define ioimprove(); ios::sync_with_stdio(0);cin.tie(0);cout.tie(0);
#define FILE(x); freopen(x".in","r",stdin);freopen(x".out","w",stdout);
int n,a[1919810],d[11][11][11][11][11][11],cnt;
signed main()
{
	ioimprove();
	cin>>n;
	for(int i = 1;i <= n;i++) cin>>a[i],d[a[i] / 100000][a[i] / 10000 % 10][a[i] / 1000 % 10][a[i] / 100 % 10][a[i] / 10 % 10][a[i] % 10]++;
	for(int _ = 1;_ <= 9;_++)
		for(int __ = 0;__ <= 9;__++)
			for(int ___ = 0;___ <= 9;___++)
				for(int ____ = 0;____ <= 9;____++)
					for(int _____ = 0;_____ <= 9;_____++)
						for(int ______ = 0;______ <= 9;______++) d[_][__][___][____][_____][______] += d[_ - 1][__][___][____][_____][______];
	for(int _ = 0;_ <= 9;_++)
		for(int __ = 1;__ <= 9;__++)
			for(int ___ = 0;___ <= 9;___++)
				for(int ____ = 0;____ <= 9;____++)
					for(int _____ = 0;_____ <= 9;_____++)
						for(int ______ = 0;______ <= 9;______++) d[_][__][___][____][_____][______] += d[_][__ - 1][___][____][_____][______];
	for(int _ = 0;_ <= 9;_++)
		for(int __ = 0;__ <= 9;__++)
			for(int ___ = 1;___ <= 9;___++)
				for(int ____ = 0;____ <= 9;____++)
					for(int _____ = 0;_____ <= 9;_____++)
						for(int ______ = 0;______ <= 9;______++) d[_][__][___][____][_____][______] += d[_][__][___ - 1][____][_____][______];
	for(int _ = 0;_ <= 9;_++)
		for(int __ = 0;__ <= 9;__++)
			for(int ___ = 0;___ <= 9;___++)
				for(int ____ = 1;____ <= 9;____++)
					for(int _____ = 0;_____ <= 9;_____++)
						for(int ______ = 0;______ <= 9;______++) d[_][__][___][____][_____][______] += d[_][__][___][____ - 1][_____][______];
	for(int _ = 0;_ <= 9;_++)
		for(int __ = 0;__ <= 9;__++)
			for(int ___ = 0;___ <= 9;___++)
				for(int ____ = 0;____ <= 9;____++)
					for(int _____ = 1;_____ <= 9;_____++)
						for(int ______ = 0;______ <= 9;______++) d[_][__][___][____][_____][______] += d[_][__][___][____][_____ - 1][______];
	for(int _ = 0;_ <= 9;_++)
		for(int __ = 0;__ <= 9;__++)
			for(int ___ = 0;___ <= 9;___++)
				for(int ____ = 0;____ <= 9;____++)
					for(int _____ = 0;_____ <= 9;_____++)
						for(int ______ = 1;______ <= 9;______++) d[_][__][___][____][_____][______] += d[_][__][___][____][_____][______ - 1];
	for(int i = 1;i <= n;i++) 
	{
		cnt += d[9 - (a[i] / 100000)][9 - (a[i] / 10000 % 10)][9 - (a[i] / 1000 % 10)][9 - (a[i] / 100 % 10)][9 - (a[i] / 10 % 10)][9 - (a[i] % 10)];
		if((a[i] / 100000 + a[i] / 100000 <= 9) && (a[i] / 10000 % 10 + a[i] / 10000 % 10 <= 9) && (a[i] / 1000 % 10 + a[i] / 1000 % 10 <= 9) && (a[i] / 100 % 10 + a[i] / 100 % 10 <= 9) && (a[i] / 10 % 10 + a[i] / 10 % 10 <= 9) && (a[i] % 10 + a[i] % 10 <= 9)) cnt--;
	}
	cout<<cnt / 2;
	
	return 0;
}
```

---

### 题解 8：题解：AT_arc136_d [ARC136D] Without Carry

- 作者：Priestess_SLG（UID 1254235）
- 发布时间：2026-04-26 17:43
- 点赞：1
- 原文链接：https://www.luogu.com.cn/article/3yxig9q9

建议降绿。把 $A_i$ 按照十进制拆成 $6$ 位，记这 $6$ 位分别为 $(v_{i,0},v_{i,1},v_{i,2},v_{i,3},v_{i,4},v_{i,5})$，则 $A_i+A_j$ 不会触发进位的充要条件就是 $\forall k\in\lbrace0,1,2,3,4,5\rbrace,v_{i,k}+v_{j,k}<10$，即合法的区间是一个连续的六面体，直接维护六维前缀和即可做到 $O(kn^k)$ 解决问题。

```cpp line-numbers
int a[N], buc[10][10][10][10][10][10];
inline void sol() {
    int n; cin >> n;
    for (int i = 1; i <= n; ++i) cin >> a[i];
    for (int i = 1; i <= n; ++i) {
        int v[6] = {0}, tmp = a[i];
        for (int j = 0; j < 6; ++j) v[j] = tmp % 10, tmp /= 10;
        ++buc[v[0]][v[1]][v[2]][v[3]][v[4]][v[5]];
    }
    for (int a = 1; a < 10; ++a)
        for (int b = 0; b < 10; ++b)
            for (int c = 0; c < 10; ++c)
                for (int d = 0; d < 10; ++d)
                    for (int e = 0; e < 10; ++e)
                        for (int f = 0; f < 10; ++f)
                            buc[a][b][c][d][e][f] += buc[a - 1][b][c][d][e][f];
    for (int a = 0; a < 10; ++a)
        for (int b = 1; b < 10; ++b)
            for (int c = 0; c < 10; ++c)
                for (int d = 0; d < 10; ++d)
                    for (int e = 0; e < 10; ++e)
                        for (int f = 0; f < 10; ++f)
                            buc[a][b][c][d][e][f] += buc[a][b - 1][c][d][e][f];
    for (int a = 0; a < 10; ++a)
        for (int b = 0; b < 10; ++b)
            for (int c = 1; c < 10; ++c)
                for (int d = 0; d < 10; ++d)
                    for (int e = 0; e < 10; ++e)
                        for (int f = 0; f < 10; ++f)
                            buc[a][b][c][d][e][f] += buc[a][b][c - 1][d][e][f];
    for (int a = 0; a < 10; ++a)
        for (int b = 0; b < 10; ++b)
            for (int c = 0; c < 10; ++c)
                for (int d = 1; d < 10; ++d)
                    for (int e = 0; e < 10; ++e)
                        for (int f = 0; f < 10; ++f)
                            buc[a][b][c][d][e][f] += buc[a][b][c][d - 1][e][f];
    for (int a = 0; a < 10; ++a)
        for (int b = 0; b < 10; ++b)
            for (int c = 0; c < 10; ++c)
                for (int d = 0; d < 10; ++d)
                    for (int e = 1; e < 10; ++e)
                        for (int f = 0; f < 10; ++f)
                            buc[a][b][c][d][e][f] += buc[a][b][c][d][e - 1][f];
    for (int a = 0; a < 10; ++a)
        for (int b = 0; b < 10; ++b)
            for (int c = 0; c < 10; ++c)
                for (int d = 0; d < 10; ++d)
                    for (int e = 0; e < 10; ++e)
                        for (int f = 1; f < 10; ++f)
                            buc[a][b][c][d][e][f] += buc[a][b][c][d][e][f - 1];
    int cnt = 0;
    for (int i = 1; i <= n; ++i) {
        int v[6] = {0}, tmp = a[i];
        for (int j = 0; j < 6; ++j) v[j] = tmp % 10, tmp /= 10;
        if (v[0] < 5 && v[1] < 5 && v[2] < 5 && v[3] < 5 && v[4] < 5 && v[5] < 5) --cnt;
        cnt += buc[9 - v[0]][9 - v[1]][9 - v[2]][9 - v[3]][9 - v[4]][9 - v[5]];
    } cout << cnt / 2 << '\n';
    assert(~cnt & 1);
}

```

---

### 题解 9：题解：AT_arc136_d [ARC136D] Without Carry

- 作者：__Deng_Rui_Song__（UID 854987）
- 发布时间：2026-04-04 10:40
- 点赞：0
- 原文链接：https://www.luogu.com.cn/article/c7u5y7ag

# preface
纪念场切
# problem
[题目传送门](/problem/AT_arc136_d)
# solution
经典老套路：枚举 $a_i$，$\mathcal{O}(1)$ 算总数。

但是如何 $\mathcal{O}(1)$ 呢？

尝试把 $a_i$ 按照位数拆开：

$a_{i,6}$，$a_{i,5}$，$a_{i,4}$，$a_{i,3}$，$a_{i,2}$，$a_{i,1}$。

比如 $114514$ 就变成了 $1$，$1$，$4$，$5$，$1$，$4$。

那么对于每个能跟 $a_i$ 匹配的 $a_j$，都有限制：
$$\forall1\le k\le6,a_{j,k}\le9-a_{i,k}$$
经典老套路：这玩意需要一个计数数组。

设 $cnt_{i_1,i_2,i_3,i_4,i_5,i_6}(\forall1\le j\le6,0\le i_j\le9)=\sum_{i=1|\forall1\le j\le6,a_{i,j}\le i_j}^n1$。

很明显，这是一个 $6$ 维前缀和（吓人）。

剩下的都是经典老套路了，随便状压+容斥就可以了，可以自己手推一下。
# code
```cpp
#include<bits/stdc++.h>
using namespace std;
int n,cnt,a[1000005],pre[1000005];//为了方便，我做了10进制状压
long long ans;
int main(){
    cin >> n;
    for (int i = 1; i <= n; i++){
        cin >> a[i];
        pre[a[i]]++;
    }
    for (int i = 1; i < 1e6; i++) for (int j = 1; j < 64; j++){//二进制状压
        int flag = 1,nxt = i,cnt = -1;
        for (int k = 0,x = 1; k < 6; k++,x *= 10) if (j >> k & 1){
            nxt -= x;
            cnt = -cnt;
            flag &= i / x % 10 >= 1;
        }//计算上一位的状态，系数，以及有没有越界
        if (flag) pre[i] += cnt * pre[nxt];
    }
    for (int i = 1; i <= n; i++){
        ans += pre[999999 - a[i]];
        bool flag = 1;
        while (a[i]){
            flag &= a[i] % 10 < 5;
            a[i] /= 10;
        }//自己可以加上自己不进位，这些需要去掉
        cnt += flag;
    }
    cout << (ans - cnt) / 2;//题面要求i<j
    return 0;
}
```

---

### 题解 10：题解：AT_arc136_d [ARC136D] Without Carry

- 作者：_pig_（UID 989034）
- 发布时间：2025-08-25 09:08
- 点赞：0
- 原文链接：https://www.luogu.com.cn/article/24fnp3o6

$\Large{\text{Solution}}$

使用高维前缀和。

只有 $6$ 位，可以用每一维记录每一位大小不超过多少的情况，可以压成一个整数，好写，把每个 $a_i$ 的位置标记后递推，然后对于每一个 $a_i$，能和它配对的就是 $s_{999999-a_i}$，也就是和 $a_i$ 加起来每一位都小于等于 $9$ 的数的个数。

注意去掉自己加自己的情况。

$\Large{\text{Code}}$
```cpp
#include <bits/stdc++.h>
#define int long long
#define x first
#define y second
using namespace std;
typedef pair <int, int> pii;
typedef long long ll;
typedef unsigned long long ull;
const double eps = 1e-10, PI = acos (-1);
const int N = 1e6 + 10, M = 2e5 + 10;
//const int mod = 1e9 + 7;
//const int mod = 998244353;

int a[N], s[N];

signed main()
{
    int n;
    cin >> n;
    for (int i = 1; i <= n; i++)
        cin >> a[i], s[a[i]]++;
    for (int i = 1; i <= 100000; i *= 10)
    {
        for (int j = 1; j <= 999999; j++)
        {
            if (j % (i * 10) / i == 0) continue;
            s[j] += s[j - i];
        }
    }
    int ans = 0;
    for (int i = 1; i <= n; i++) ans += s[999999 - a[i]];
    for (int i = 1; i <= n; i++)
    {
        bool flag = true;
        while (a[i])
        {
            if (a[i] % 10 >= 5)
            {
                flag = false;
                break;
            }
            a[i] /= 10;
        }
        ans -= flag;
    }
    cout << ans / 2 << "\n";
    return 0;
}
```

---

### 题解 11：题解：AT_arc136_d [ARC136D] Without Carry

- 作者：harmis_yz（UID 993404）
- 发布时间：2024-11-15 18:05
- 点赞：0
- 原文链接：https://www.luogu.com.cn/article/ytku8kbg

题解摘自[做题记录](https://www.luogu.com.cn/article/3frkfgyz)。

## 分析

考虑对于 $a_i$，一个 $a_j$ 与其相加不会进位，当且仅当对于每个 $k$，都有：$a_{i,k}+a_{j,k} \le 9$。

那么我们对于每个 $i$ 就得到了 $\log_{10} a_i$ 个限制，第 $j$ 个限制 $b_j$ 表示与其相加不进位的数第 $j$ 位不能超过 $b_j$。那么做一个 $6$ 维的前缀和就行了。

这里对于一个 $k$ 维的前缀和，我们可以在 $O(kn^k)$ 内求解。一共跑 $k$ 次前缀和，第 $i$ 次前缀和有：$s_{a_1,a_2,\dots,a_k}\to s_{a_1,a_2,\dots,a_k}+s_{a_1,a_2,\dots,a_{i}-1,a_{i+1},\dots,a_k}$。

## 代码

```cpp
il void solve(){
	n=rd;int ans=0;
	for(re int i=1;i<=n;++i){
		int x=rd,k=0;
		for(re int j=1;j<=6;++j) b[i][++k]=9-(x%10),x/=10;
		++s[9-b[i][1]][9-b[i][2]][9-b[i][3]][9-b[i][4]][9-b[i][5]][9-b[i][6]];
	}
	for(re int a=0;a<=9;++a)
	for(re int b=0;b<=9;++b)
	for(re int c=0;c<=9;++c)
	for(re int d=0;d<=9;++d)
	for(re int e=0;e<=9;++e)
	for(re int f=0;f<=9;++f)
		if(a>0) s[a][b][c][d][e][f]+=s[a-1][b][c][d][e][f];
	for(re int a=0;a<=9;++a)
	for(re int b=0;b<=9;++b)
	for(re int c=0;c<=9;++c)
	for(re int d=0;d<=9;++d)
	for(re int e=0;e<=9;++e)
	for(re int f=0;f<=9;++f)
		if(b>0) s[a][b][c][d][e][f]+=s[a][b-1][c][d][e][f];
	for(re int a=0;a<=9;++a)
	for(re int b=0;b<=9;++b)
	for(re int c=0;c<=9;++c)
	for(re int d=0;d<=9;++d)
	for(re int e=0;e<=9;++e)
	for(re int f=0;f<=9;++f)
		if(c>0) s[a][b][c][d][e][f]+=s[a][b][c-1][d][e][f];
	for(re int a=0;a<=9;++a)
	for(re int b=0;b<=9;++b)
	for(re int c=0;c<=9;++c)
	for(re int d=0;d<=9;++d)
	for(re int e=0;e<=9;++e)
	for(re int f=0;f<=9;++f)
		if(d>0) s[a][b][c][d][e][f]+=s[a][b][c][d-1][e][f];
	for(re int a=0;a<=9;++a)
	for(re int b=0;b<=9;++b)
	for(re int c=0;c<=9;++c)
	for(re int d=0;d<=9;++d)
	for(re int e=0;e<=9;++e)
	for(re int f=0;f<=9;++f)
		if(e>0) s[a][b][c][d][e][f]+=s[a][b][c][d][e-1][f];
	for(re int a=0;a<=9;++a)
	for(re int b=0;b<=9;++b)
	for(re int c=0;c<=9;++c)
	for(re int d=0;d<=9;++d)
	for(re int e=0;e<=9;++e)
	for(re int f=0;f<=9;++f)
		if(f>0) s[a][b][c][d][e][f]+=s[a][b][c][d][e][f-1];	
	for(re int i=1;i<=n;++i){
		bool fl=1;
		for(re int j=1;j<=6;++j) if(((9-b[i][j])*2>9)) fl=0;
		if(fl) --ans;
		ans+=s[b[i][1]][b[i][2]][b[i][3]][b[i][4]][b[i][5]][b[i][6]]; 
	}
	printf("%lld\n",ans/2);
    return ;
}
```

---

