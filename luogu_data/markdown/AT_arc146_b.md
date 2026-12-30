# AT_arc146_b [ARC146B] Plus and AND

- 难度：提高+/省选−（difficulty=4）
- 提供者：洛谷
- 时间限制：5000 ms
- 内存限制：1048576 KB
- 题目链接：https://www.luogu.com.cn/problem/AT_arc146_b

## 题目描述

给定一个长度为 $N$ 的非负整数序列 $A=(A_1,A_2,\dots,A_N)$。你可以进行不超过 $M$ 次如下操作（也可以一次都不进行）：

- 选择一个满足 $1 \leq i \leq N$ 的整数 $i$，将 $A_i$ 增加 $1$。

操作结束后，从 $A$ 中选择 $K$ 个元素。

请你求出所选 $K$ 个元素的按位与（bitwise AND）的最大值。

按位与（bitwise AND）运算的定义如下：  
对于整数 $A,B$，$A$ 和 $B$ 的按位与 $A \mathrm{AND} B$，其二进制表示中每一位 $2^k$（$k \geq 0$）的数值为 $A$ 和 $B$ 的该位都为 $1$ 时为 $1$，否则为 $0$。

例如，$3 \mathrm{AND} 5 = 1$（二进制为 $011 \mathrm{AND} 101 = 001$）。  
一般地，$k$ 个整数 $p_1,p_2,\dots,p_k$ 的按位与定义为 $(\dots((p_1 \mathrm{AND} p_2) \mathrm{AND} p_3)\dots\mathrm{AND} p_k)$，并且可以证明与顺序无关。

## 输入格式

输入从标准输入中给出，格式如下：

> $N$ $M$ $K$ $A_1$ $A_2$ $\dots$ $A_N$

## 输出格式

输出答案。

## 样例

### 样例输入 #1

```text
4 8 2
1 2 4 8
```

### 样例输出 #1

```text
10
```

### 样例输入 #2

```text
5 345 3
111 192 421 390 229
```

### 样例输出 #2

```text
461
```

## 提示

### 限制条件

- $1 \leq K \leq N \leq 2 \times 10^5$
- $0 \leq M < 2^{30}$
- $0 \leq A_i < 2^{30}$
- 输入均为整数。

### 样例解释 1

可以按如下步骤使得选出的 $2$ 个元素的按位与达到 $10$：

- 对 $A_3$ 进行 $6$ 次操作，使 $A_3=10$。
- 对 $A_4$ 进行 $2$ 次操作，使 $A_4=10$。
- 选择 $A_3,A_4$，这两个元素的按位与为 $10$。

无法使选出的 $2$ 个元素的按位与达到 $11$ 或更大，因此答案为 $10$。

由 ChatGPT 4.1 翻译

## 题解（共 2 篇，已抓取 2 篇）

### 题解 1：[ARC146B] Plus and AND 题解

- 作者：Phartial（UID 376161）
- 发布时间：2022-12-10 11:27
- 点赞：5
- 原文链接：https://www.luogu.com.cn/article/xbx74llz

由于有式子 $2^n>\sum_{i=0}^{n-1}2^i$，所以考虑按位贪心。

假设当前正在考虑第 $i$ 位，那么把第 $j$ 个数的第 $i$ 位变成 $1$ 的代价为 $\max(0,2^i-j\bmod 2^{i+1})$。把所有数的代价算出来，取前 $k$ 小的代价，如果加起来不大于 $m$，那么把答案的第 $i$ 位设为 $1$ 肯定最优。把前 $k$ 小的数的贡献加到对应的数上，然后删掉所有第 $i$ 位为 $0$ 的数（因为这些数是不能被选择的），继续判断下一位即可。

```cpp
#include <algorithm>
#include <iostream>

using namespace std;
using LL = long long;

const int kN = 2e5 + 1;

int k, n, m, a[kN], b[kN], d[kN], ans, _a[kN];

int main() {
  ios_base::sync_with_stdio(0), cin.tie(0), cout.tie(0);
  cin >> n >> m >> k;
  for (int i = 1; i <= n; ++i) {
    cin >> a[i];
  }
  for (int i = 31; i >= 0 && n >= k; --i) {
    for (int j = 1; j <= n; ++j) {
      d[j] = j;
      b[j] = max(0LL, (1LL << i) - (a[j] & ((1LL << i + 1) - 1)));  // 计算代价
    }
    sort(d + 1, d + n + 1, [](int i, int j) { return b[i] < b[j]; });
    LL s = 0;
    for (int j = 1; j <= k; ++j) {  // 选代价前 k 小的数
      s += b[d[j]];
    }
    if (s <= m) {                     // 如果可行
      m -= s, ans |= 1 << i;          // 将答案的这一位设为 1
      for (int j = 1; j <= k; ++j) {  // 修改对应的数
        a[d[j]] += b[d[j]];
      }
      int _n = 0;
      for (int j = 1; j <= n; ++j) {  // 删掉不能选的数
        if (a[j] >> i & 1) {
          _a[++_n] = a[j];
        }
      }
      copy_n(_a + 1, n = _n, a + 1);
    }
  }
  cout << ans;
  return 0;
}
```

---

### 题解 2：题解：AT_arc146_b [ARC146B] Plus and AND

- 作者：shaotianyu（UID 781761）
- 发布时间：2026-08-20 16:50
- 点赞：1
- 原文链接：https://www.luogu.com.cn/article/5h4vtrzf

### 题意

给定 $n$ 个数，允许 $m$ 次对某个数加 $1$ 的操作。最后要求选出 $k$ 个数，使它们按位与和最大。

### 分析

当 $k$ 个数按位与和的结果二进制表示的第 $i$ 位是 $1$ 时，就一定有这 $k$ 个数的二进制表示的第 $i$ 位都是 $1$。于是我们可以考虑构造答案的第 $i$ 位是 $0$ 还是 $1$。

考虑到第 $i$ 位如果是 $1$，则会对答案产生 $2^i$ 的贡献。这个贡献是很大的，因为即使我们将 $0$ 到 $i-1$ 位全部设为 $1$，其贡献 $\sum^{i-1}_{j=0} 2^j=2^i-1<2^i$，不如选择第 $i$ 位。所以如果第 $i$ 位能选，那就必选第 $i$ 位。

于是我们枚举每一位，如果选了，那么我们会存在一个目标答案 $y$，那么对于每一个数 $x$，都需要通过消耗一定代价，使得 $y$ 中的所有 $1$，$x$ 中也有，即找到一个 $x' \& y = y$。

计算出代价后，选择前 $k$ 小的代价加起来即可，如果不超过 $m$，那么说明这个目标 $y$ 是可达的，此时更新答案。


### 代码
```cpp
#include<bits/stdc++.h>
#define rep(i,a,b) for(int i=(a);i<=(b);i++)
#define per(i,a,b) for(int i=(a);i>=(b);i--)
#define int long long
using namespace std;
const int N=2e5+10;
int ans,n,m,k,a[N],b[N];

int cost(int x,int y){
	int res=0;
	per(i,30,0){
		if((y>>i)&1){
			if(!((x>>i)&1)){
				int mod=1ll<<i;
				int need=mod-(x%mod);
				res+=need,x+=need;
			}
		}
	}
	return res;
}

signed main(){
	cin>>n>>m>>k;
	rep(i,1,n) scanf("%lld",&a[i]);
	per(j,30,0){
		int tot=0,target=ans|(1ll<<j);
		rep(i,1,n) b[i]=cost(a[i],target);
		sort(b+1,b+n+1);
		rep(i,1,k) tot+=b[i];
		if(tot<=m) ans=target;
	}
	cout<<ans;
	return 0;
} 
```

---

