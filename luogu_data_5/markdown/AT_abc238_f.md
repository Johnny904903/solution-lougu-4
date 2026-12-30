# AT_abc238_f [ABC238F] Two Exams

- 难度：提高+/省选−（difficulty=5）
- 提供者：洛谷
- 时间限制：2000 ms
- 内存限制：1048576 KB
- 题目链接：https://www.luogu.com.cn/problem/AT_abc238_f

## 题目描述

在高桥王国，有 $N$ 位编号为 $1$ 到 $N$ 的国民参加了竞赛编程考试。  
考试分为两轮，第 $i$ 个人在第一轮考试中获得了第 $P_i$ 名，在第二轮考试中获得了第 $Q_i$ 名。  
此外，在每一轮考试中，没有多人获得相同的名次。也就是说，表示名次的数列 $P,Q$ 都是 $1$ 到 $N$ 的一个排列。

高桥王国的总统いろは酱需要根据这次考试的结果，从 $N$ 个人中选出 $K$ 人作为代表，参加竞赛编程的世界大会。  
在选拔代表时，必须满足以下条件：

- 不存在一对 $(x, y)$，其中 $x$ 是代表，$y$ 不是代表，且 $P_x > P_y$ 且 $Q_x > Q_y$。
  - 换句话说，不能出现这样一种情况：在两轮考试中，$y$ 的名次都比 $x$ 更靠前，但 $x$ 被选为代表而 $y$ 没有被选为代表。

いろは酱想知道，满足上述条件的代表选法有多少种。  
由于答案可能非常大，请输出答案对 $998244353$ 取模后的结果。

## 输入格式

输入按以下格式从标准输入读入。

> $N$ $K$ $P_1$ $P_2$ $\dots$ $P_N$ $Q_1$ $Q_2$ $\dots$ $Q_N$

## 输出格式

请输出一个整数，表示满足条件的代表选法数量。

## 样例

### 样例输入 #1

```text
4 2
2 4 3 1
2 1 4 3
```

### 样例输出 #1

```text
3
```

### 样例输入 #2

```text
33 16
1 2 3 4 5 6 7 8 9 10 11 12 13 14 15 16 17 18 19 20 21 22 23 24 25 26 27 28 29 30 31 32 33
33 32 31 30 29 28 27 26 25 24 23 22 21 20 19 18 17 16 15 14 13 12 11 10 9 8 7 6 5 4 3 2 1
```

### 样例输出 #2

```text
168558757
```

### 样例输入 #3

```text
15 7
4 9 7 5 6 13 2 11 3 1 12 14 15 10 8
4 14 9 12 7 15 1 2 8 11 3 5 13 6 10
```

### 样例输出 #3

```text
23
```

## 提示

### 限制条件

- 所有输入均为整数。
- $1 \leq N \leq 300$
- $1 \leq K \leq N$
- $P,Q$ 都是 $1$ 到 $N$ 的一个排列。

### 样例解释 1

- 选择第 $1$ 个人和第 $2$ 个人作为代表是没有问题的。
- 选择第 $1$ 个人和第 $3$ 个人作为代表时，由于第 $4$ 个人在两轮考试中的名次都比第 $3$ 个人更靠前，因此对于 $(x, y) = (3, 4)$，违反了题目中的条件。
- 选择第 $1$ 个人和第 $4$ 个人作为代表是没有问题的。
- 选择第 $2$ 个人和第 $3$ 个人作为代表时，对于 $(x, y) = (3, 1)$，违反了题目中的条件。
- 选择第 $2$ 个人和第 $4$ 个人作为代表是没有问题的。
- 选择第 $3$ 个人和第 $4$ 个人作为代表时，对于 $(x, y) = (3, 1)$，违反了题目中的条件。
最终，满足条件的选法共有 $3$ 种。

### 样例解释 2

从 $33$ 个人中选出 $16$ 个人的方案数为 $\binom{33}{16} = 1166803110$，所有方案都满足题目中的条件。因此，输出 $1166803110$ 对 $998244353$ 取模后的结果 $168558757$。

由 ChatGPT 4.1 翻译

## 题解（共 8 篇，已抓取 8 篇）

### 题解 1：[ABC238F] Two Exams 题解

- 作者：JSQ_（UID 778847）
- 发布时间：2024-02-05 15:41
- 点赞：5
- 原文链接：https://www.luogu.com.cn/article/01f7cvc6

# 思路

首先按照 $P$ 从小到大排序，这样的话只用考虑 $Q$。

设 $f_{i,j,k}$ 表示从前 $i$ 个数中选 $j$ 个，其中未选的人的 $Q$ 值最小为 $k$。

考虑第 $i$ 个人选活不选：

* 选，需要满足 $Q_i < k$，因为 $P_i \ge k$，$f_{i,j,k}=f_{i-1,j-1,k}$。
* 不选，$f_{i,j,\min(k,Q_i)}=f_{i-1,j,k}$

最后答案为 $\sum^{n+1}_{i=1}{f_{n,K,i}}$。

时间复杂度为 $O(N^3)$

# 代码

```cpp
/*Code by Ji-Siqi*/
/*Begin*/
#include <bits/stdc++.h>
#define mod 998244353
using namespace std;
using ll = long long;
using cint = const int;

cint N = 305;

ll f[N][N][N];

int main() {
	int n, K;
	pair <int, int> p[N];
	cin >> n >> K;
	for (int i = 1; i <= n; i++) 
		cin >> p[i].first;
	for (int i = 1; i <= n; i++) 
		cin >> p[i].second;
	sort(p + 1, p + n + 1);
	f[0][0][n + 1] = 1;
	for (int i = 0; i < n; i++) 
		for (int j = 0; j <= K; j++) 
			for (int k = 1; k <= n + 1; k++) {
				if (p[i + 1].second < k && j != K) 
					f[i + 1][j + 1][k] = (f[i + 1][j + 1][k] + f[i][j][k]) % mod;
				f[i + 1][j][min(k, p[i + 1].second)] = (f[i + 1][j][min(k, p[i + 1].second)] + f[i][j][k]) % mod;
			}
	ll ans = 0;
	for (int i = 1; i <= n + 1; i++) 
		ans = (ans + f[n][K][i]) % mod;
	cout << ans;

	return 0;
}
/*End*/
```

---

### 题解 2：[题解]AT_abc238_f [ABC238F] Two Exams

- 作者：WaterSun（UID 383395）
- 发布时间：2023-08-17 15:57
- 点赞：3
- 原文链接：https://www.luogu.com.cn/article/nwrakrar

# 思路

首先对于这种题目多半是要先以 $a_i$ 排序的，这样我们可以消除 $a_i$ 的限制，只需要考虑 $b_i$ 的限制即可。

定义 $dp_{i,j}$ 表示在前 $i$ 个人中选 $j$ 个人的合法方案数。但是这样不知道前面选取人的 $b_i$ 的大小。

因此，重新定义 $dp_{i,j,k}$ 表示在前 $i$ 个人中选 $j$ 个人，且在没有选的人中 $\min(b_p) = k$ 的合法方案数。

对于第 $i$ 个人，有两种情况：

1. 不选，那么容易得到状态转移方程 $dp_{i,j,\min(k,b_i)} = dp_{i - 1,j,k}$。

2. 选，那么状态转移方程为 $dp_{i,j + 1,k} = dp_{i - 1,j,k}$。

答案就是 $\sum_{i = 1}^{n + 1}dp_{n,m,i}$。

# code

```cpp
#include <bits/stdc++.h>
#define int long long
#define fst first
#define snd second
#define re register

using namespace std;

typedef pair<int,int> pii;
const int N = 310,mod = 998244353;
int n,m,ans;
int dp[N][N][N];
pii arr[N];

inline int read(){
	int r = 0,w = 1;
	char c = getchar();
	while (c < '0' || c > '9'){
		if (c == '-') w = -1;
		c = getchar();
	}
	while (c >= '0' && c <= '9'){
		r = (r << 3) + (r << 1) + (c ^ 48);
		c = getchar();
	}
	return r * w;
}

signed main(){
	n = read();
	m = read();
	for (re int i = 1;i <= n;i++) arr[i].fst = read();
	for (re int i = 1;i <= n;i++) arr[i].snd = read();
	sort(arr + 1,arr + n + 1);
	dp[0][0][n + 1] = 1;
	for (re int i = 1;i <= n;i++){
		for (re int j = 0;j <= min(i,m);j++){
			for (re int k = 1;k <= n + 1;k++){
				dp[i][j][min(k,arr[i].snd)] = (dp[i][j][min(k,arr[i].snd)] + dp[i - 1][j][k]) % mod;
				if (k > arr[i].snd) dp[i][j + 1][k] = (dp[i][j + 1][k] + dp[i - 1][j][k]) % mod;
			}
		}
	}
	for (re int i = 1;i <= n + 1;i++) ans = (ans + dp[n][m][i]) % mod;
	printf("%lld",ans);
	return 0;
}
```

---

### 题解 3：先读题

- 作者：Alastair（UID 576639）
- 发布时间：2023-12-26 23:36
- 点赞：2
- 原文链接：https://www.luogu.com.cn/article/eue2kc9c

题意简化：

给定长度为 $n$ 的序列 $P$ 和 $Q$，在这 $1 \sim n$ 中选择 $k$ 个整数 $x$，使得不存在一个没有被选的整数 $y$，$P_y < P_x$ 且 $Q_y < Q_x$，问有多少种方案。

直接求解过于复杂，我们可以通过排序的方式消掉一维条件，然后现在只有 $Q_x < Q_y$ 这一条件。

考虑状态设计：

状态：$(i, j, s)$ 表示考虑到排序后第 $i$ 个整数，选择了 $j$ 个数字，在前 $i$ 个整数中没被选择的整数 $y$ 的 $\min \{Q_y \}$ 为 $s$。

转移：

$(i, j, s) \to (i + 1, j + 1, s)$，其中 $Q_{i + 1} < s, j + 1 < n,i + 1 \le n$。

选择第 $i$ 个整数，因为 $P$ 序列已经排好序了，所以要想选择第 $i$ 个整数只能 $Q_i < s$ 才是合法状态。

$(i, j, s) \to (i + 1, j, \min \{ s, Q_{i + 1} \})$，其中 $i + 1 \le n$。

不选择第 $i$ 个整数。

拓扑序：

$i$ 从小到大。

时空复杂度：

时间复杂度：$O(n ^ 3)$。

空间复杂度：$O(n ^ 3)$。

代码如下：

```cpp
#include<bits/stdc++.h>
#define pir pair<int, int>

using namespace std;

const int N = 305;
const int mod = 1e9 + 7;

pir a[N];
int n, k, ans, dp[N][N][N];

int main(){
	cin >> n >> k;
	for(int i = 1; i <= n; i++){
		cin >> a[i].first;
	}
	for(int i = 1; i <= n; i++){
		cin >> a[i].second;
	}
	sort(a + 1, a + n + 1, [](const pir &a, const pir &b){ return a.first < b.first; });
	dp[0][0][n + 1] = 1;
	for(int i = 0; i < n; i++){
		for(int j = 0; j <= k; j++){
			for(int s = 1; s <= n + 1; s++){
				if(a[i + 1].second < s && j < k){
					dp[i + 1][j + 1][s] = (dp[i + 1][j + 1][s] + dp[i][j][s]) % mod;
				}
				dp[i + 1][j][min(s, a[i + 1].second)] = (dp[i + 1][j][min(s, a[i + 1].second)] + dp[i][j][s]) % mod;
			}
		}
	}
	for(int i = 1; i <= n + 1; i++){ // n 可能等于 k，注意细节
		ans = (ans + dp[n][k][i]) % mod;
	}
	cout << ans;
	return 0;
}
```

切勿抄袭。

---

### 题解 4：题解：AT_abc238_f [ABC238F] Two Exams

- 作者：_Kenma_（UID 750163）
- 发布时间：2024-09-27 21:34
- 点赞：1
- 原文链接：https://www.luogu.com.cn/article/7povtyga

# AT_abc238_f 解题报告

## 前言

一道 AT 风格的 AT 计数题。

## 思路分析

考虑朴素 DP。设 $f_{i,j,min_p,min_q}$ 表示在前 $i$ 个数中选 $j$ 个，未选择的数中，$p$ 的最小值为 $min_p$，$q$ 的最小值为 $min_q$。考虑每个数选或不选转移即可。

但是这样做的复杂度是 $O(n^3k)$ 的。考虑优化掉一维。

注意到 $p$ 和 $q$ 都是排列，考虑将 $p$ 升序排序，这样 $i$ 的大小可以代表 $p_i$ 的大小。相应地，设 $f_{i,j,min_q}$，各变量含义同上。

考虑怎样转移，不难发现：

$$f_{i,j,k}=f_{i,j,k}+f_{i-1,j-1,k} \cdot [q_i<k]$$

$$f_{i,j,min(q_i,k)}=f_{i,j,min(q_i,k)}+f_{i-1,j,k}$$

第一个柿子是选 $q_i$ 的情况，第二个是不选的情况。注意转移的合法性。

边界为：$f_{0,0,n+1}=1$。

这样我们把复杂度优化到了 $O(n^2k)$。可以通过本题。

## 代码实现

```cpp
#include<bits/stdc++.h>
#define int long long
using namespace std;
const int mod=998244353;
int n,k,ans,f[305][305][305];
struct node{
	int p,q;
}h[305];
bool cmp(node a,node b){
	return a.p<b.p;
}
signed main(){
	ios::sync_with_stdio(false);
	cin.tie(0);
	cout.tie(0);
	cin>>n>>k;
	for(int i=1;i<=n;i++){
		cin>>h[i].p;
	}
	for(int i=1;i<=n;i++){
		cin>>h[i].q;
	}
	sort(h+1,h+1+n,cmp);
	f[0][0][n+1]=1;
	for(int i=1;i<=n;i++){
		for(int j=0;j<=min(i,k);j++){
			for(int t=1;t<=n+1;t++){
				if(h[i].q<t && j) f[i][j][t]=(f[i][j][t]+f[i-1][j-1][t])%mod;
				f[i][j][min(t,h[i].q)]=(f[i][j][min(t,h[i].q)]+f[i-1][j][t])%mod;
			}
		}
	}
	for(int i=1;i<=n+1;i++){
		ans=(ans+f[n][k][i])%mod;
	} 
	cout<<ans;
	return 0;
}
```
## 后记

一道不错的 DP 题，DP 转移比较自然，瓶颈在于排序。

但是我只独立想出了 $O(n^3k)$。

---

### 题解 5：[ABC238F] Two Exams 题解

- 作者：2020luke（UID 689810）
- 发布时间：2024-02-29 22:45
- 点赞：1
- 原文链接：https://www.luogu.com.cn/article/qaavrzsm

# [[ABC238F] Two Exams](https://www.luogu.com.cn/problem/AT_abc238_f)

## 思路解析

这题很麻烦，因为有两个维度。所以可以想到先按照第一维排序，这样就不需要考虑第二维的问题。其次再发现数据范围小，可以想到能用 dp 做，接下来就考虑如何 dp。首先我们要知道我们遍历到了第几个公民，同时还要知道还剩下几个代表名额，同时我们还需要思考第二维对选择代表的影响。于是想到 $f_{i,j,k}$ 表示考虑完了前 $i$ 个人，选了 $j$ 个公民做代表，在没有被选为代表的人中第二维的值最小的值是 $k$。原因是我们已经按照第一位排好了序，当前的人在第一维上的排名一定落后于第二维是 $k$ 的人，如果当前人在第二维上依然落后于 $k$，就必定不可以选。

然后考虑状态转移，分为选和不选两种情况。

- 如果不选，$j$ 不变，但需要更新 $k$，所以可得 $f_{i,j,\min(k,q_{i})} \gets f_{i-1,j,k}$

- 如果选，则 $j$ 需要加一，同时比较 $q_{i}$ 和 $k$，可得 $f_{i,j,k} \gets f_{i-1,j-1,k}$

最后的答案就是 $\sum_{i=1}^{n+1}f_{n,m,i}$。

细节：初始时没有一个人不选，$k$ 为 $n+1$，以及统计答案时也有可能没有一个人不选，记得遍历到 $n+1$。

时间复杂度：第一维枚举每一个人，第二维枚举选几个人，第三维枚举当前最小值，因此为 $O(mn^{2})$。

## code

```cpp
#include<bits/stdc++.h>
using namespace std;
#define PII pair<int, int>
#define fir first
#define sec second
const int N = 310, mod = 998244353;
int n, m, f[N][N][N];
PII a[N];
int main() {
	cin >> n >> m;
	for(int i = 1; i <= n; i++) {
		cin >> a[i].fir; 
	}
	for(int i = 1; i <= n; i++) {
		cin >> a[i].sec;
	}
	sort(a + 1, a + n + 1, [](PII x, PII y) { return x.fir < y.fir;});
	f[0][0][n + 1] = 1;
	for(int i = 1; i <= n; i++) {
		for(int j = 0; j <= m; j++) {
			for(int k = 1; k <= n + 1; k++) {
				f[i][j][min(a[i].sec, k)] = (f[i][j][min(a[i].sec, k)] + f[i - 1][j][k]) % mod;	//不选的情况
				if(j > 0 && a[i].sec < k) {	//判断，不能使当前人的排名落后于 k
					f[i][j][k] = (f[i][j][k] + f[i - 1][j - 1][k]) % mod; //选的情况
				}
			}
		}
	}
	int ans = 0;
	for(int i = 1; i <= n + 1; i++) ans = (ans + f[n][m][i]) % mod;	//统计以每一个数结尾的情况
	cout << ans;
	return 0;
}
```

---

### 题解 6：题解：AT_abc238_f [ABC238F] Two Exams

- 作者：KMYC（UID 1428495）
- 发布时间：2026-10-25 17:47
- 点赞：0
- 原文链接：https://www.luogu.com.cn/article/v154hfa7

考虑先按一维从大到小排序，这样消除一维的限制后只需要考虑另一维的大小关系，看到数据范围很小考虑 dp 做，然后按顺序考虑每一个人选还是不选，如果遇到了比当前最弱的人强的人，因为两项成绩都一定更强，所以这个人就必须选，否则选或不选都可以，如果选，那么这个人就会成为新的最弱的人，维护当前选的人中的最弱的人的排名做记忆化搜索就好了。

```cpp
#include<bits/stdc++.h>
#define int long long
using namespace std;
const int N=305;
const int mod=998244353; 
int n,k;
struct node{ int p,q; }a[N];
bool mem[N][N][N];
int cache[N][N][N];
int dfs(int dep,int pick,int mx){
	if(dep==n+1&&pick==k) return 1;
	if(dep>n||pick>k) return 0;
	if(mem[dep][pick][mx]) return cache[dep][pick][mx]%mod;
	mem[dep][pick][mx]=true; 
	if(mx>a[dep].q) return cache[dep][pick][mx]=dfs(dep+1,pick+1,mx)%mod;
	else return cache[dep][pick][mx]=(dfs(dep+1,pick+1,a[dep].q)+dfs(dep+1,pick,mx))%mod;
}
signed main(){ 
	cin>>n>>k;
	for(int i=1;i<=n;i++) cin>>a[i].p;
	for(int i=1;i<=n;i++) cin>>a[i].q;
	sort(a+1,a+1+n,[](node x,node y){ return x.p>y.p; });
	cout<<dfs(1,0,0);
	return 0;
}
```

---

### 题解 7：题解：AT_abc238_f [ABC238F] Two Exams

- 作者：yr409892525（UID 1094030）
- 发布时间：2025-08-07 20:57
- 点赞：0
- 原文链接：https://www.luogu.com.cn/article/iqj07w2x

### 题解：AT_abc238_f [ABC238F] Two Exams
二位偏序 + DP。

按照常规二位偏序的处理，第一步需要将一个维度消除，可以使用排序。              

若一个国民 $i$ 未被选中，国民 $j$ 被选中，且 $i<j$，就必须满足 $Q_i > Q_j$。          

所以可以设计状态 $f_{i,j,k}$ 代表枚举到第 $i$ 个人，且当前选了 $j$ 个，未被选择的 $Q_i$ 最小值为 $k$ 的方案数。             

常规背包 DP 即可。
```cpp
#include <bits/stdc++.h>
#define int long long

using namespace std;
using Pii = pair<int, int>;

const int kMaxN = 305, ko = 998244353;

int n, m;
Pii a[kMaxN];
int f[kMaxN][kMaxN][kMaxN];

signed main() {
	cin >> n >> m;
	for (int i = 1; i <= n; i++) {
		cin >> a[i].first;
	}
	for (int i = 1; i <= n; i++) {
		cin >> a[i].second;
	}
	sort(a + 1, a + n + 1);
	f[0][0][n + 1] = 1;
	for (int i = 0; i < n; i++) {
		for (int j = 0; j <= m; j++) {
			for (int k = 1; k <= n + 1; k++) {
				(f[i + 1][j][min(k, a[i + 1].second)] += f[i][j][k]) %= ko;
				(a[i + 1].second < k) && ((f[i + 1][j + 1][k] += f[i][j][k]) %= ko);
			}
		}
	}
	int ans = 0;
	for (int i = 1; i <= n + 1; i++) {
		ans = (ans + f[n][m][i]) % ko;
	}
	cout << ans;
	return 0;
}
```

---

### 题解 8：AT_abc238_f

- 作者：apiad（UID 1251532）
- 发布时间：2024-03-01 22:13
- 点赞：1
- 原文链接：https://www.luogu.com.cn/article/xtv665u7

$n$ 是 $300$ 级别，送给你的是 $O(n^3)$ 时间复杂度的解法，首先考虑区间 Dp，我们可以先按照 $a$ 这一维度排序，然后就只用考虑 $b$ 这边了。$dp_{i,j,x}$ 代表的是考虑到第 $i$ 个点，选了 $j$ 人了，此时未选择的人中 $b_i$ 最小是 $x$。转移的方式是：如果可以新加入人：$dp_{i+1,j+1,x}$ 加上 $dp_{i,j,x}$。如果不加人：$dp_{i+1,j,\min(x,b_{i+1})}$ 加上 $dp_{i,j,k}$。最后的答案是 $\sum_{i=0}^{n+1} dp_{n,k,i}$。状态表示中写了 $b_i$ 但实际上排序的需要，我们可以开一个 pair 来解决。[link](https://atcoder.jp/contests/abc238/submissions/50708939)。

---

