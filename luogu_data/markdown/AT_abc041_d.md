# AT_abc041_d [ABC041D] 徒競走

- 难度：提高+/省选−（difficulty=4）
- 提供者：洛谷
- 时间限制：3000 ms
- 内存限制：262144 KB
- 题目链接：https://www.luogu.com.cn/problem/AT_abc041_d

## 题目描述

[problemUrl]: https://atcoder.jp/contests/abc041/tasks/abc041_d

给定一个有向无环图（DAG），请计算该图的拓扑排序方案数。

## 输入格式

第一行包含两个整数 $N$ 和 $M$，分别表示顶点数和边数。

接下来的 $M$ 行，每行包含两个整数 $x$ 和 $y$，表示存在一条从顶点 $x$ 指向顶点 $y$ 的有向边。

## 输出格式

输出一个整数，表示该有向无环图的拓扑排序方案数。

## 样例

### 样例输入 #1

```text
3 2
2 1
2 3
```

### 样例输出 #1

```text
2
```

### 样例输入 #2

```text
5 5
1 2
2 3
3 5
1 4
4 5
```

### 样例输出 #2

```text
3
```

### 样例输入 #3

```text
16 1
1 2
```

### 样例输出 #3

```text
10461394944000
```

## 提示

- $1 \leq N \leq 16$
- $0 \leq M \leq N(N-1)/2$
- $1 \leq x, y \leq N$
- 输入保证图是有向无环图（DAG）。

由 ChatGPT 4.1 翻译

## 题解（共 5 篇，已抓取 5 篇）

### 题解 1：求 DAG 拓扑排序方案数

- 作者：StayAlone（UID 409236）
- 发布时间：2023-03-09 17:23
- 点赞：8
- 原文链接：https://www.luogu.com.cn/article/jxuojjp4

[例题](https://www.luogu.com.cn/problem/AT_abc041_d)

此题可以直接转化为对 $x_i\to y_i$ 连边后，拓扑排序的方案数。此问题无多项式复杂度解，可以通过状压做到 $\mathcal O(n\cdot2^n)$。

设 $f_s$ 表示选择点集为 $s$，满足要求的方案数。转移时通过类似拓扑的顺序转移。

若当前的点集为 $s$，考虑新增一个点 $x$。定义增加后的点集为 $s'$。若这个点的所有儿子都在点集 $s$ 中，且这个点不在点集 $s$ 中，则可以钦定 $x$ 放在最前面，那么 $f_{s'}$ 中就要累加一个 $f_s$。因此，找到所有满足条件的 $x$，就可以获得答案。换句话说，就是对于一个点集，累加当某个点在最前面时的方案数。

写了两种写法，一种顺推，一种记搜。都还挺好理解的。

写法一：
```cpp
int n, m, son[MAXN]; ll f[MAXN];

int main() {
	read(n, m);
	rep1(i, 1, m) {
		int x, y; read(x, y);
		son[x] |= 1 << y - 1;
	} f[0] = 1;
	rep1(s, 0, (1 << n) - 1) rep1(x, 1, n) {
		if ((son[x] & s) == son[x] && !(s >> x - 1 & 1)) f[s | (1 << x - 1)] += f[s];
	} printf("%lld", f[(1 << n) - 1]);
	rout;
}
```

写法二：
```cpp
int n, m, son[MAXN]; ll f[MAXN];

il ll dfs(int s) {
	if (~f[s]) return f[s];
	f[s] = 0;
	rep1(i, 1, n) {
		int s2 = s ^ (1 << i - 1);
		if (s >> (i - 1) & 1 && (son[i] & s2) == son[i]) f[s] += dfs(s2);
	} return f[s];
}

int main() {
	read(n, m);
	rep1(i, 1, m) {
		int x, y; read(x, y);
		son[x] |= 1 << y - 1;
	} f[0] = 1; fill(f + 1, f + (1 << n), -1);
	printf("%lld", dfs((1 << n) - 1));
	rout;
}

```

---

### 题解 2：AT_abc041_d [ABC041D] 徒競走 题解

- 作者：sto_5k_orz（UID 675466）
- 发布时间：2023-07-19 18:38
- 点赞：5
- 原文链接：https://www.luogu.com.cn/article/rigwc9f5

状压 DP 好题。

首先，考虑 $dp_i$ 为目前已经遍历过的点集为 $i$ 的方案数。

那么假如现在要新增加一个节点 $j$，必须满足：

1. $j$ 不在点集中

1. $j$ 的所有儿子都在点集中

此时可以加入 $j$ 节点。

这里用逆推，初始化时 $dp_{0}=1$，即没有点权为一种方案。

```cpp
#include<bits/stdc++.h>
using namespace std;
#define int long long
const int N = 17; int son[N], n, dp[1 << N], m;
signed main() {
	cin >> n >> m;
	while(m--) {
		int x, y; cin >> x >> y; x--, y--;
		son[x] |= (1 << y);
	}
	dp[0] = 1;
	for(int i = 0; i < (1 << n); i++) {
		for(int j = 0; j < n; j++) {
			if(i & (1 << j)) continue;
			if((i & son[j]) != son[j]) continue;
			dp[i | (1 << j)] += dp[i];
		}
	}
	cout << dp[(1 << n) - 1];
	return 0;
}
```

---

### 题解 3：徒競走

- 作者：syzxzqy（UID 759821）
- 发布时间：2023-07-25 16:44
- 点赞：4
- 原文链接：https://www.luogu.com.cn/article/jgkc6vks

[题目传送门](https://www.luogu.com.cn/problem/AT_abc041_d)  
状压 DP 的模板题。  
如果你不会状压 DP，请看这篇[博客](https://www.luogu.com.cn/blog/xcg--123/ti-xie-p1896-scoi2005-hu-fou-qin-fan)。  
我们对选取情况进行状态压缩，一个位置上为 1，那么表示这个位置已经选择;这个位置上为 0，那么表示这个位置没选择。  
$dp_{i,j}$ 表示选择了第 $i$ 个数，状压情况为 $j$ 的方案数。  
我们枚举当前选取第几个数 ($i$)、之前选取的情况（$pre$）和新选的位置（$j$），计算出现在选取的情况（$now=pre+2^j$）。  
如果当前情况满足每个 $x_j$ 出现在 $y_j$ 前面（时刻满足不出现有了 $y_j$ 但没有 $x_j$ 的情况），当前情况的方案数（$dp_{i,now}$）就会增加 $dp_{i-1,pre}$。  
时间复杂度：$O(n^2m2^n)$。  
由于过程中会有不符合的情况，直接跳过循环，所以时间还是充裕的。  
### 代码  
```cpp
#include<bits/stdc++.h>
using namespace std;
typedef long long ll;
int n,N,m,i,pre,now,j,f[20],x[400],y[400];
ll dp[20][65546];
bool check(int now){
	int i,t=0;
	for(i=1;i<=n;++i) f[i]=0;//清空 
	while(now) f[++t]=now&1,now>>=1;//求出每个位置是否选过 
	for(i=1;i<=m;++i)
		if(f[y[i]]&&!f[x[i]])//如果yi选了，但xi没选，这个方案就不成立 
			return 0;
	return 1;
}
signed main(){
	ios::sync_with_stdio(0);cin.tie(0);cout.tie(0);
	cin>>n>>m;
	for(i=1;i<=m;++i) cin>>x[i]>>y[i];
	dp[0][0]=1;N=1<<n;
	for(i=1;i<=n;++i)//枚举当前选取第几个数
		for(pre=0;pre<N;++pre){ //枚举之前选取的所有情况
			if(dp[i-1][pre]==0) continue;
			//dp[i-1][pre]=0时就表示之前选取的情况不可能实现，无需继续操作。 
			for(j=0;j<n;++j){//枚举当前选取的数
				now=pre|(1<<j);
				if(now!=pre&&check(now))
				//如果j没选过，并满足条件，方案数增加
					dp[i][now]+=dp[i-1][pre];
			}
		}
	cout<<dp[n][N-1];
}
```

---

### 题解 4：题解：AT_abc041_d [ABC041D] 徒競走

- 作者：Listedzero（UID 1394370）
- 发布时间：2025-12-27 11:00
- 点赞：1
- 原文链接：https://www.luogu.com.cn/article/9fumes10

### 题目分析

观察样例，应该至少可以模糊的感受到拓扑排序数是可以沿拓扑序先后关系去累加的。那么如何从没有一个点推到包含所有点呢？

![](https://cdn.luogu.com.cn/upload/image_hosting/q65xh7cx.png)

而回到拓扑排序本身的过程：不断去选入度为零的点。所以我们在逆拓扑序递推时，二进制枚举当前状态，模拟加点，且加的这个点的所有指向的点都在这个二进制表示的点集内，即 $son_i$ 与二进制状态 $t$ 的交集为 $son_i$，且加入的点 $i$ 不在集合 $t$ 中。

模拟一下，如图，点集 $\{4,5,6\}$ 加入点 $3$ 累加更新 $\{3,4,5,6\}$ 的方案数就是合法的，但点集 $\{5,6\}$ 就不能通过加入点 $3$ 累加更新 $\{3,5,6\}$ 的方案数。

那么根据这个转移关系，可以得到以下核心代码：

```cpp
for(int t=0;t<(1<<n);t++)
  for(int i=1;i<=n;i++)
    if(((t&son[i])==son[i])&&(((1<<(i-1))&t)==0))
      f[t|(1<<(i-1))]+=f[t];
```

就不放完整代码了，欢迎指正！

---

### 题解 5：AT_abc041_d [ABC041D] 徒競走 题解

- 作者：Walter_Fang（UID 609249）
- 发布时间：2023-08-05 16:36
- 点赞：0
- 原文链接：https://www.luogu.com.cn/article/m1ahubi2

翻译已经非常言简意赅了，题目大意就不说了。

### 思路/解析

状压 dp。

我们用 $f_i$ 保存已经遍历过的点集为 $i$ 的方案数量，那么当要加入一个新节点 $j$ 时，节点 $j$ 的所有子节点必须全部在点集 $i$ 中。

需要注意的是，最初我们将没有点权看作第一种方案，即 $f_0=1$。

### 代码

```cpp
#include<bits/stdc++.h>
using namespace std;
typedef long long ll;
const ll N=2e5+10;
ll n,m,x,y,i,j,a[N],f[N]={1};
int main(){
	cin>>n>>m;
	for(i=1;i<=m;i++)cin>>x>>y,a[x]|=1<<y-1;
	for(i=0;i<(1<<n);i++)
		for(j=1;j<=n;j++)
			if((a[j]&i)==a[j]&&!(i>>j-1&1))
				f[i|(1<<j-1)]+=f[i];
	cout<<f[(1<<n)-1];
}
```

---

