# AT_abc104_c [ABC104C] All Green

- 难度：提高+/省选−（difficulty=4）
- 提供者：洛谷
- 时间限制：2000 ms
- 内存限制：1048576 KB
- 题目链接：https://www.luogu.com.cn/problem/AT_abc104_c

## 题目描述

编程竞赛网站 *AtCode* 提供了一套算法题集。每道题目根据难度被赋予了不同的分数。对于每个 $1 \leq i \leq D$ 的整数 $i$，有 $p_i$ 道分值为 $100i$ 的题目。这 $p_1 + \dots + p_D$ 道题目就是 AtCode 上收录的全部题目。

AtCode 的用户拥有一个被称为“综合得分”的数值。用户的综合得分由以下两部分组成：

- 基础得分：用户所解所有题目的分数之和。
- 完成奖励：如果用户解完了所有分值为 $100i$ 的 $p_i$ 道题目，则除了基础得分外，还能获得 $c_i$ 分的完成奖励（$1 \leq i \leq D$）。

刚成为 AtCode 新用户的高桥君还没有解过任何题目。他的目标是让综合得分达到 $G$ 分或以上。为此，他至少需要解多少道题目？

## 输入格式

输入以如下格式从标准输入读入。

> $D$ $G$  
> $p_1$ $c_1$  
> $p_2$ $c_2$  
> $\vdots$  
> $p_D$ $c_D$

## 输出格式

输出为达到综合得分 $G$ 分所需解答的最小题目数。保证一定可以达到目标分数（见约束条件）。

## 样例

### 样例输入 #1

```text
2 700
3 500
5 800
```

### 样例输出 #1

```text
3
```

### 样例输入 #2

```text
2 2000
3 500
5 800
```

### 样例输出 #2

```text
7
```

### 样例输入 #3

```text
2 400
3 500
5 800
```

### 样例输出 #3

```text
2
```

### 样例输入 #4

```text
5 25000
20 1000
40 1000
50 1000
30 1000
1 1000
```

### 样例输出 #4

```text
66
```

## 提示

## 约束条件

- $1 \leq D \leq 10$
- $1 \leq p_i \leq 100$
- $100 \leq c_i \leq 10^6$
- $100 \leq G$
- 输入中的所有数值均为整数。
- $c_i, G$ 均为 $100$ 的倍数。
- 一定存在解，使得综合得分可以达到 $G$ 分。

## 样例解释 1

在本例中，AtCode 有 $3$ 道 $100$ 分的题目和 $5$ 道 $200$ 分的题目。解完所有 $100$ 分题目可获得 $500$ 分的完成奖励，解完所有 $200$ 分题目可获得 $800$ 分的完成奖励。高桥君的目标是让综合得分达到 $700$ 分或以上。实现目标的一种方法是解 $4$ 道 $200$ 分题目，获得 $800$ 分基础得分。但如果解完全部 $3$ 道 $100$ 分题目，则基础得分为 $300$ 分，加上 $500$ 分的完成奖励，总分为 $800$ 分，可以用更少的题目数达成目标。

## 样例解释 2

与样例 1 类似，但这次高桥君的目标是 $2000$ 分。在这种情况下，必须解完所有 $5$ 道 $200$ 分题目，并且还需再解 $2$ 道 $100$ 分题目，综合得分才能达到 $2000$ 分。

## 样例解释 3

再次与样例 1 类似，但这次目标为 $400$ 分。只需解 $2$ 道 $200$ 分题目即可达成目标。

## 样例解释 4

只有 $1$ 道 $500$ 分的题目，即使只有一道题，也可以通过解完它获得完成奖励。

由 ChatGPT 4.1 翻译

## 题解（共 3 篇，已抓取 3 篇）

### 题解 1：AT4231 [ABC104C] All Green 题解

- 作者：Zachary_Cloud（UID 159548）
- 发布时间：2021-04-10 12:52
- 点赞：6
- 原文链接：https://www.luogu.com.cn/article/vyp7g16o

对于这道题，我们考虑 DP。

理由：

题目数据范围：

- $1 \le D \le 10$

- $1 \le p_i \le 100$

（组数不超过 $10$ 组且 $p_i$ 这么小，~~良心出题人~~）

那么，DP 怎么实现呢？

我们定义一个数组 $dp_{i,j}$，表示在前 $i$ 套题目范围内，做了 $j$ 题，所能得的最大分值。

具体说明见以下代码：

```cpp
#include <bits/stdc++.h>
using namespace std;
int d, p[20], c[20], dp[20][1010], g, ans;
int main() {
	cin >> d >> g;
	for (int i = 1; i <= d; ++i) {cin >> p[i] >> c[i]; ans += p[i];}
	//ans 表示题目的总数
	for (int i = 1; i <= d; ++i) //枚举 1 到 d 套题目
		for (int j = 0; j <= p[i]; ++j) //枚举对于前 i-1 套题目，又新做在第 i 套的 j 套题目
			for (int k = 0; k <= ans - j; ++k) //枚举前 i-1 套做的题目数
				if (j != p[i]) dp[i][j+k] = max(dp[i][j+k], dp[i-1][k] + j*i*100); //分两种情况讨论：第一种是没有做完第 i 套的题目，也就是说不能获得第 i 套题目的加分
				else dp[i][j+k] = max(dp[i][j+k], dp[i-1][k] + j*i*100 + c[i]); //第二种情况是做完第 i 套的题目
	for (int i = 0; i <= ans; ++i) if (dp[d][i] >= g) {cout << i << endl; return 0;} //暴力枚举做的题目数，如果比目标值大，则输出
	return 0;
}
```

---

### 题解 2：题解 AT4231

- 作者：_edge_（UID 208653）
- 发布时间：2021-08-17 23:38
- 点赞：2
- 原文链接：https://www.luogu.com.cn/article/oicrqsan

写 AT 的时候碰到了这道 DP 题。

性质非常显然，不过状态是要优化考虑将答案作为状态。

设 $f_i$ 表示做了 $i$ 道题目可以得到的最多分数。

然后考虑奖金，就是做完 $a_i$ 道题目。

转移方程式为：

若 $j=a_i$ 那么 $f_i=\max(f_{i-j}+j \times i \times 100+b_i)$。

否则的话，$f_i=\max(f_{i-j}+j \times i \times 100)$。

最后枚举一下答案就可以了。

```cpp
#include <iostream>
#include <cstdio>
using namespace std;
const int INF=1005;
int n,g,f[INF],a[INF],b[INF];
signed main()
{
        scanf("%d %d",&n,&g);
        for (int i=1; i<=n; i++)
                scanf("%d %d",&a[i],&b[i]);
        for (int i=1; i<=n; i++) {
                for (int j=1000; j>=0; j--) {
                        for (int k=min(j,a[i]); k>=0; k--) {
                                f[j]=max(f[j],f[j-k]+k*i*100+((k==a[i]) ? b[i] : 0));
                        }
                }
                // cout<<f[1]<<"\n";
        }
        for (int i=0; i<=1000; i++) {
                if (f[i]>=g) {
                        cout<<i<<"\n";
                        return 0;
                }
        }
        return 0;
}

```

---

### 题解 3：AT4231 [ABC104C] All Green题解

- 作者：Otomachi_Una_（UID 248400）
- 发布时间：2021-03-28 09:53
- 点赞：1
- 原文链接：https://www.luogu.com.cn/article/mm92vrpp

观察到这题的 $D$ 较小，考虑 $2^n$ 的算法，即 dfs 。

其实这道题要用贪心，如果做了某个题单的就必须先把它做完，最后再找分值最大的题目填充不足。

用 $used_i$ 记录分值为 $i$ 的题是否刷光，用 dfs 进行搜索 $used$ ，再用 calc 函数计算补充即可。

## _code_

```cpp
#include<cstdio>
#include<iostream>
#include<algorithm>
#include<cmath>
using namespace std;
const int MAXN=11;
const int MR=1e2+5;
int d,g;
int p[MAXN];
int c[MAXN];
bool used[MAXN]={0};//是否使用
int ans=1e9;
int calc(int s){//返回至少还要做少提
	for(int i=d;i>=1;i--)
		if(!used[i]){
			if(g-s>=p[i]*i*100) return 1e9;//如果最大做不完，返回无穷大
			else return ceil((g-s)/(i*100.0));
		}
	return 1e9;
}
void dfs(int t,int s,int n){//搜索层，分值和，题目个数
	if(s>=g){
		ans=min(ans,n);
		return;
	}//总分达到，停止搜索
	ans=min(ans,n+calc(s));//停止AK题单，单做题
	if(t>d) return;
	used[t]=false;
	dfs(t+1,s,n);//不做
	used[t]=true;
	dfs(t+1,s+p[t]*100*t+c[t],n+p[t]);//做
}
int main(){
	cin>>d>>g;
	for(int i=1;i<=d;i++)
		cin>>p[i]>>c[i];
	dfs(1,0,0);
	cout<<ans;
	return 0;
}
```

---

