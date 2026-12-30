# AT_joi2022ho_c 選挙で勝とう (Let's Win the Election)

- 难度：省选/NOI−（difficulty=6）
- 提供者：洛谷
- 时间限制：1600 ms
- 内存限制：1048576 KB
- 题目链接：https://www.luogu.com.cn/problem/AT_joi2022ho_c

## 题目描述

JOI 国由 $N$ 个州组成，每个州编号为 $1$ 到 $N$。2022 年，JOI 国将举办总统选举。在这次选举中，每个州都会进行投票，获胜的候选人将获得该州分配的 $1$ 票。

理惠打算通过演讲提升自己在各州的信任度，从而赢得选举。具体来说，演讲会产生如下效果：

- 在州 $i$（$1 \leq i \leq N$）的总演讲时间达到 $A_i$ 小时时，可以获得该州分配的 $1$ 票。
- 在州 $i$（$1 \leq i \leq N$）的总演讲时间达到 $B_i$ 小时时，可以获得 $1$ 名协助者。获得的协助者可以继续进行演讲，增加总演讲时间。
- 但有些州无法获得协助者，这种情况下 $B_i = -1$。除此之外，保证 $B_i \geq A_i$。

此外，从州 $i$ 获得的协助者可以在其他州进行演讲，也可以在同一个州同时有多个人进行演讲。例如，如果某州有 $2$ 个人同时演讲 $x$ 小时，则该州的总演讲时间会增加 $2x$ 小时。演讲时间可以不是整数。州与州之间的移动时间可以忽略不计。

由于投票日临近，理惠希望尽快获得目标的 $K$ 票。

给定各州的信息，请编写程序求出获得 $K$ 票所需的最短时间。

## 输入格式

输入通过标准输入给出，格式如下。所有输入均为整数。

> $N$ $K$ $A_1$ $B_1$ $A_2$ $B_2$ $\vdots$ $A_N$ $B_N$

## 输出格式

请输出获得 $K$ 票所需的最短时间，输出一行。只要你的答案与标准答案的绝对误差不超过 $0.01$，即可视为正确。输出必须为以下两种格式之一：

- 整数。（如：`123`，`0`，`-2022`）
- 整数、小数点、若干数字，三者不加空格连续输出。（如：`123.4`，`-123.00`，`0.00288`）

例如，不能输出如 `1.23456e+05` 或 `1.23456e5` 这样的科学计数法。

## 样例

### 样例输入 #1

```text
3
3
1 5
2 3
4 5
```

### 样例输出 #1

```text
5.500000000000000
```

### 样例输入 #2

```text
7
4
4 -1
11 -1
6 -1
12 -1
36 -1
11 -1
20 -1
```

### 样例输出 #2

```text
32.000000000000000
```

### 样例输入 #3

```text
5
3
4 -1
5 -1
6 -1
7 7
8 8
```

### 样例输出 #3

```text
11.500000000000000
```

### 样例输入 #4

```text
7
5
28 36
11 57
20 35
19 27
31 33
25 56
38 51
```

### 样例输出 #4

```text
62.166666666666664
```

### 样例输入 #5

```text
20
14
106 277
175 217
170 227
164 245
118 254
139 261
142 270
185 200
162 241
153 239
128 264
103 299
147 248
158 236
160 232
183 205
194 197
135 260
153 234
128 260
```

### 样例输出 #5

```text
644.203571428571422
```

## 提示

### 限制条件

- $1 \leq N \leq 500$。
- $1 \leq K \leq N$。
- $1 \leq A_i \leq 1\,000$（$1 \leq i \leq N$）。
- $A_i \leq B_i \leq 1\,000$ 或 $B_i = -1$（$1 \leq i \leq N$）。

### 子任务

1.（5 分）$B_i = -1$（$1 \leq i \leq N$）。
2.（5 分）$B_i = -1$ 或 $B_i = A_i$（$1 \leq i \leq N$）。
3.（11 分）$N \leq 7$。
4.（12 分）$N \leq 20$。
5.（33 分）$N \leq 100$。
6.（11 分）$K = N$。
7.（23 分）无额外限制。

---

### 样例解释 1

按如下顺序进行选举活动，可以在 $5.5$ 小时内获得所有州的选票。
1. 理惠在州 $2$ 演讲 $2$ 小时，获得该州选票。
2. 理惠在州 $2$ 再演讲 $1$ 小时，获得该州协助者。
3. 理惠和 $1$ 名协助者在州 $3$ 演讲 $2$ 小时，获得该州选票。
4. 理惠和 $1$ 名协助者在州 $1$ 演讲 $0.5$ 小时，获得该州选票。

该输入样例满足子任务 $3, 4, 5, 6, 7$ 的限制。

---

### 样例解释 2

按如下顺序进行选举活动，可以在 $32$ 小时内获得 $4$ 票。
1. 理惠在州 $1$ 演讲 $4$ 小时，获得该州选票。
2. 理惠在州 $2$ 演讲 $11$ 小时，获得该州选票。
3. 理惠在州 $3$ 演讲 $6$ 小时，获得该州选票。
4. 理惠在州 $6$ 演讲 $11$ 小时，获得该州选票。

该输入样例满足子任务 $1, 2, 3, 4, 5, 7$ 的限制。

---

### 样例解释 3

按如下顺序进行选举活动，可以在 $11.5$ 小时内获得 $3$ 票。
1. 理惠在州 $4$ 演讲 $7$ 小时，获得该州选票和协助者。
2. 理惠在州 $1$ 演讲 $4$ 小时，获得该州选票。同时，$1$ 名协助者在州 $2$ 演讲 $4$ 小时。
3. 理惠和 $1$ 名协助者在州 $2$ 演讲 $0.5$ 小时，获得该州选票。

该输入样例满足子任务 $2, 3, 4, 5, 7$ 的限制。

---

### 样例解释 4

该输入样例满足子任务 $3, 4, 5, 7$ 的限制。

---

### 样例解释 5

该输入样例满足子任务 $4, 5, 7$ 的限制。

由 ChatGPT 4.1 翻译

## 题解（共 5 篇，已抓取 5 篇）

### 题解 1：题解：AT_joi2022ho_c 選挙で勝とう (Let's Win the Election)

- 作者：fish_love_cat（UID 754021）
- 发布时间：2026-07-03 17:09
- 点赞：11
- 原文链接：https://www.luogu.com.cn/article/qu41xvuq

集训例题。

双倍经验：P8162

---

首先直接贪心是错的，考虑到有可能会有点 $B$ 比 $A$ 大很多，与其多一个人吃增益还不如直接不选 $B$ 减总量。

不妨按照 $B$ 来升序排序，然后我们在最后一个选择 $B$ 的位置后面断开，容易发现前缀是一定会被选满的，不然的话我们可以把最后一个 $B$ 前移。所以可以枚举前缀，钦定前缀被填满，最优化填法。

考虑 dp，令 $dp_{i,j}$ 表示处理了前 $i$ 个元素，有 $j$ 个元素被选择为 $B$ 的最小代价。

显然 $B$ 的位置贡献是好算的，显然需要按照 $B$ 升序执行来吃掉 $B$，但是 $A$ 就不行了，一定是所有的 $B$ 执行完以后再做，然而执行的 $B$ 的数量是不确定的。

考虑直接多枚举一个 $B$ 的数量 $k$，然后代入这个去做，最后只看 dp 出来 $j=k$ 的部分即可。

最后再对于每个前缀统计后缀前 $k$ 小，倒着扫用堆维护一下即可。

时间复杂度 $O(n^3+n^2\log n)$。

```cpp
#include<bits/stdc++.h>
using namespace std;
struct fish{
    double a,b;
}a[505];
bool cmp(fish x,fish y){
    return x.b<y.b;
}
double dp[505][505];
int main(){
    int n,K;
    cin>>n>>K;
    for(int i=1;i<=n;i++)
    cin>>a[i].a>>a[i].b,
    a[i].b=(a[i].b==-1?1e9:a[i].b);
    sort(a+1,a+1+n,cmp);
    double ans=1e9;
    for(int i=1;i<=K;i++){
        for(int k=0;k<=n;k++)
        for(int j=1;j<=n+1;j++)
        dp[k][j]=1e9;
        dp[0][1]=0;
        for(int j=0;j<n;j++)
        for(int k=1;k<=j+1&&k<=i;k++){
            if(dp[j][k]>=5e8)continue;
            if(dp[j][k]+a[j+1].b*1.0/k<dp[j+1][k+1])
            dp[j+1][k+1]=dp[j][k]+a[j+1].b*1.0/k;
            if(dp[j][k]+a[j+1].a*1.0/i<dp[j+1][k])
            dp[j+1][k]=dp[j][k]+a[j+1].a*1.0/i;
        }
        priority_queue<double>q;
        for(int j=n;j>K;j--)
        q.push(-a[j].a);
        ans=min(ans,dp[K][i]);
        double sum=0;
        for(int j=K;j;j--){
            q.push(-a[j].a);
            sum-=q.top();
            q.pop();
            if(dp[j-1][i]>1e8)continue;
            ans=min(ans,dp[j-1][i]+(sum)*1.0/i);
        }
    }
    printf("%.15lf",ans);
    return 0;
}
// 大概是那群想把辛美尔捧为英雄的人擅自做的吧。
// 没有拔出勇者之剑的勇者，这样的故事，对于英雄来说是不需要的吧。

// 所谓的英雄，无论如何都会被后世的人擅自美化。
// 最终，在这不断美化的过程中，就连最初的原型都会逐渐消逝。
```

---

### 题解 2：题解：AT_joi2022ho_c 選挙で勝とう (Let&#39;s Win the Election)

- 作者：Louis_1346（UID 515836）
- 发布时间：2024-09-23 12:09
- 点赞：1
- 原文链接：https://www.luogu.com.cn/article/herlovgu

## 题解：AT_joi2022ho_c 選挙で勝とう (Let&#39;s Win the Election)

### 题目描述

一共有 $n$ 个人，你需要获得 $k$ 张选票。

每个人需要与你谈话 $a_i$ 个小时才会给你选票。

当然，如果你与这个人谈话时间超过了 $b_i$，他便会和你一起和别人谈话（意思是你获得选票的速度提升了 $1$）

$b_i$ 为 $-1$ 时表示这个人不能帮你谈话。现在问最小时间。

### 思路

首先，肯定是先拉人再去找选票。

然后很容易想到贪心，但是是错的，因为有一些人选 $a_i$ 比选 $b_i$ 要更划算。

所以考虑 dp。

首先，我们先枚举我们选多少个 $b_i$，转移的时候 $a_i$ 就知道其具体的时间。

设$dp_{i,j,k}$ 表示前 $i$ 个人中选了 $j$ 个 $b_i$，$k$ 个 $a_i$。 转移分为选 $a_i$，$b_i$ 和不选。

但是这样 dp 就是 $O(n^3)$，加上枚举多少人来帮忙就已经超时了。

于是，我们考虑性质。在最后一个 $b_i$ 之前，是不可能不选的，不然最后一个换到不选的坑定更优。

于是，改变 $dp_{i,j}$ 表示前面 $i$ 个人中选了 $j$ 个 $b_i$。 然后从 $dp_{i,cnt}$ 转移到答案即可。

复杂度 $O(n^3)$，瓶颈在 dp。

### code

```cpp
#include<bits/stdc++.h>
using namespace std;
#define inf 1e9 
const int maxn=1000;
struct node{
	int x,da;
}arr[maxn];
double dp[maxn][maxn];
bool cmp(node a,node b){
	return a.da<b.da;
}
int min_[maxn][maxn];
void init(int n){
	priority_queue<int> q;
	for(int i=1;i<=n;i++){
		int sum=0;
		for(int j=i;j<=n;j++){
			q.push(arr[j].x);
			sum+=arr[j].x;
		}
		for(int j=n-i+1;j>=1;j--){
			min_[i][j]=sum;
			sum-=q.top();
			q.pop();
		}
	}
}
int main(){
	int n,k;
	scanf("%d%d",&n,&k);
	int cnt=0;
	for(int i=1;i<=n;i++){
		scanf("%d%d",&arr[i].x,&arr[i].da);
		if(arr[i].da==-1) arr[i].da=inf;	
		else cnt++;
	}
	sort(arr+1,arr+1+n,cmp);
	init(n);
	
	double ans=1e9;
	for(int f=0;f<=cnt;f++){
		for(int i=0;i<=n;i++){
			for(int j=0;j<=cnt;j++){
				dp[i][j]=1e9;
			}
		}
		dp[0][0]=0;
		int per=f+1;
		for(int i=1;i<=n;i++){
			for(int j=0;j<=min(i,f);j++){
				dp[i][j]=min(dp[i][j],dp[i-1][j]+arr[i].x*1.0/per);
				if(j!=0)
				dp[i][j]=min(dp[i][j],dp[i-1][j-1]+arr[i].da*1.0/j);
			}
		}
		for(int i=f;i<=k;i++){
			ans=min(ans,dp[i][f]+min_[i+1][k-i]*1.0/per);
		}
		
	}
	printf("%.2lf",ans);
} 






```

---

### 题解 3：题解：AT_joi2022ho_c 選挙で勝とう (Let's Win the Election)

- 作者：cdlight（UID 230989）
- 发布时间：2026-03-02 17:01
- 点赞：0
- 原文链接：https://www.luogu.com.cn/article/3rj5gnrm

这道题特别容易想到假贪心。  
必然先找人再演讲拉票。但是经过简单验证，直接按 $B_i$ 排序挨个拉人是没有前途的。  
反例：
##### 输入
```
2 2
99 100
5 99
```
##### 输出
```
102.5000000
```
解释：第二个人只比第一个人好找一点点，但是不找他可以节省特别多的时间。

观测数据范围，只要你不跟我一样犯混蛋就会感觉其实是 dp。不过还是要先按 $B_i$ 排序。发现在找的最后一个助手之前的州，如果既不投票也不找助手，那么将最后一个助手换过来必然更优，所以在最后一个助手前的所有州必然都投了票。  
设计状态，枚举计划找 $w$ 个助手，$dp_{i,j}$ 表示演讲完前 $i$ 个州，找了 $j$ 个助手所需要的最少时间。还需要解决从 $i$ 州开始后面只投票的州选择 $j$ 个的最少时间，贪心按 $a_i$ 选就可以了。预处理这个为 $f_{i,j}$，dp 时直接用。  
转移式子：$dp_{i,j}=\max\{dp_{i-1,j}+\frac{a_i}{w+1},dp_{i-1,j-1}+\frac{b_i}{j}\}$

代码：
```cpp
#include<iostream>
#include<algorithm>
#include<cstdio>
#include<cstring>
#include<queue>
using namespace std;
typedef long long ll;
ll n,s;
struct node{
	ll a,b;
}t[550];
bool cmp(node a,node b){
	return a.b<b.b;
}
double dp[550][550],ans=1e18;
ll f[550][550];
priority_queue<ll> q;
int main(){
	cin>>n>>s;
	for(int i=1;i<=n;i++){
		cin>>t[i].a>>t[i].b;
		if(t[i].b==-1)t[i].b=1e18;
	}
	sort(t+1,t+n+1,cmp);
	for(int i=n;i>=1;i--){
		ll sum=0;while(!q.empty())q.pop();
		for(int j=n;j>=i;j--){
			q.push(t[j].a);sum+=t[j].a;
		}
		for(int j=n-i+1;j;j--){
			f[i][j]=sum;sum-=q.top();q.pop();
		}
	}
	
	for(int w=0;w<=s;w++){
		memset(dp,0x43,sizeof(dp));
		dp[0][0]=0;
		for(int i=1;i<=n;i++){
			for(int j=0;j<=i&&j<=w;j++){
				dp[i][j]=dp[i-1][j]+t[i].a*1.0/(w+1);
				if(t[i].b!=1e18&&j){
					dp[i][j]=min(dp[i][j],dp[i-1][j-1]+t[i].b*1.0/j);
				}
			}
		}
		for(int i=w;i<=s;i++){
			ans=min(ans,dp[i][w]+f[i+1][s-i]*1.0/(w+1));
		}
	}
	printf("%.15lf",ans);
	return 0;
}

```

---

### 题解 4：AT_joi2022ho_c 選挙で勝とう

- 作者：Kingna（UID 411727）
- 发布时间：2024-09-10 22:18
- 点赞：0
- 原文链接：https://www.luogu.com.cn/article/3gj1ft6e

首先要先把协作者买出来，再对于之后的州把买的协作者全部用上。则我们可以先枚举需要的协作者数量 $x$，可以知道的是：我们枚举选择哪些 $x$ 个协作者，再在剩下的州中选择 $A_i$ 最小的 $K-x$ 个州即可。则考虑 dp。我们对 $B_i$ 进行排序后，协作者就只在前 $K$ 个进行买卖。

我们可以发现：当两个协作州之间有反对州时，将反对州与后面一个协作州位置交换一定会更优。则定义 $f_{i,j}$ 表示前 $i$ 个州，选 $j$ 个协作州的最小代价，且前 $i$ 个州要么协作要么投票。

dp 复杂度 $O(n^2)$，总复杂度 $O(n^3)$。

```cpp
#include <bits/stdc++.h>
using namespace std;

#define int long long
#define PII pair<int, int>
#define _for(i, a, b) for (int i = (a); i <= (b); i++)
#define _pfor(i, a, b) for (int i = (a); i >= (b); i--)

const int N = 505;
int n, k, sum[N][N], cnt;
double dp[N][N], res = 2e9;

struct edge {
	int a, b;
}ed[N];

signed main() {
	cin >> n >> k;
	_for(i, 1, n) cin >> ed[i].a >> ed[i].b;
	_for(i, 1, n) {
		cnt += (ed[i].b != -1);
		if (ed[i].b == -1) ed[i].b = 2e9;
	}
	sort(ed + 1, ed + n + 1, [](edge x, edge y) {
		return x.b < y.b;
	});
	memset(sum, 0x3f, sizeof sum);
	_for(i, 1, n + 1) sum[i][0] = 0;
	_pfor(i, n, 1) {
		_for(j, 1, n - i + 1) {
			sum[i][j] = min(sum[i + 1][j], sum[i + 1][j - 1] + ed[i].a);
		}
	}
	cnt = min(cnt, k);
	_for(cas, 0, cnt) {
		memset(dp, 0x7f, sizeof dp);
		dp[0][0] = 0;
		_for(i, 1, k) {
			_for(j, 0, cas) {
				dp[i][j] = min(dp[i][j], dp[i - 1][j] + 1.0 * ed[i].a / (cas + 1));
				if (j) dp[i][j] = min(dp[i][j], dp[i - 1][j - 1] + 1.0 * ed[i].b / j);
			}
		}
		_for(i, cas, k) res = min(res, dp[i][cas] + 1.0 * sum[i + 1][k - i] / (cas + 1));
	}
	printf("%.15lf", res);
}
```

---

### 题解 5：题解：AT_joi2022ho_c 選挙で勝とう (Let&#39;s Win the Election)

- 作者：Leeb（UID 1095492）
- 发布时间：2024-09-02 09:39
- 点赞：1
- 原文链接：https://www.luogu.com.cn/article/30o2raoj

贪心+DP。

首先，一定是所有协作者同时在同一个州演讲，这样才最优。

然后，假设我们已经知道所有州的方案（支持、支持+协作、反对），那我们一定是先按照从小到大的顺序拿下所有“支持+协作”州，这样最优。

然后我们先考虑枚举“支持+协作”州的数量，然后 dp。

设 $f_{i, j, k}$ 表示考虑到第 $i$ 个州，有 $j$ 个支持州，有 $k$ 个“支持+协作”州，即 $k$ 个协作者的最优时间方案。dp 的时间复杂度为 $O(n^3)$，再加上枚举“支持+协作”州的数量，总时间复杂度 $O(n^4)$。考虑优化。

经过一番探索，我们可以发现：当两个“支持+协作”州之间有反对州时，将反对州与后面一个“支持+协作”州位置交换一定会更优。进一步得到：两个“支持+协作”州之间一定没有反对州。那我们就可以去枚举最后一个“支持+协作”州的位置 $i$，这样就省去了之前 $k$ 那一维，最后一个“支持+协作州”后面的答案就是 $[i + 1, n]$ 中选择 $k - i$ 个 $a_i$ 的最小和，这部分可以使用背包预处理。dp 的复杂度也降到了 $O(n^2)$，总的时间复杂度为 $O(n^3)$。可以通过。

参考代码：
```cpp
// Code by Leeb
// Powered by Visual Studio Code
// -- More and More vegetales, what should I do?
// -- AFO! AFO YYDS!
#include <bits/stdc++.h>
// #include <cstdio>
// #include <cstring>
// #include <algorithm>
#define N 505
#define inf 0x3f3f3f3f
#define endl '\n'
#define elif else if
// #define int long long 
#define ll long long
#define ub upper_bound
#define lb lower_bound
#define ls (x << 1)
#define rs (x << 1 | 1)
#define PII pair<int, int>
#define fir first
#define sec second
#define mem(a, x) memset(a, x, sizeof(a))
using namespace std;
int n, k, cntb; double ans, f[N][N], v[N][N];
struct Node {
	int a, b;
	inline bool operator < (const Node &oth) const {
		return b < oth.b;
	}
} a[N];
inline int in() {
	int a = 0; bool f = 0; char ch = getchar();
	while (ch < '0' || ch > '9') {
		if (ch == '-') f = 1; ch = getchar();
	}
	while (ch >= '0' && ch <= '9')
		a = (a << 1) + (a << 3) + (ch ^ 48), ch = getchar();
	if (f) return ~a + 1;
	return a;
}
inline void print(int x) {
	if (x < 0) putchar('-'), x = ~x + 1;
	if (x > 9) print(x / 10);
	putchar(x % 10 + '0');
}
inline void out(int x, char ch) {
	print(x);
	putchar(ch);
}
inline void init() {
	n = in(), k = in(); ans = inf;
	for (int i = 1; i <= n; ++i) {
		a[i].a = in(), a[i].b = in();
		cntb += (a[i].b != -1);
		a[i].b = (a[i].b != -1) ? a[i].b : inf;
	}
}
inline void work() {
	stable_sort(a + 1, a + 1 + n); mem(v, 0x7f);
	for (int i = 1; i <= n + 1; ++i) v[i][0] = 0;
	for (int i = n; i; --i) {
		for (int j = 1; j <= n - i + 1; ++j)
			v[i][j] = min({ inf * 1.0, v[i + 1][j], v[i + 1][j - 1] + a[i].a });
	}
	cntb = min(k, cntb);
	for (int cb = 0; cb <= cntb; ++cb) {
		mem(f, 0x7f);
		f[0][0] = 0;
		for (int i = 1; i <= k; ++i) {
			for (int j = 0; j <= cb; ++j) {
				f[i][j] = min(f[i][j], f[i - 1][j] + 1.0 * a[i].a / (cb + 1));
				if (j > 0) f[i][j] = min(f[i][j], f[i - 1][j - 1] + 1.0 * a[i].b / j);
			}
		}
		for (int i = cb; i <= k; ++i) ans = min(ans, f[i][cb] + 1.0 * v[i + 1][k - i] / (cb + 1));
	}
	printf("%.6lf\n", ans);
}
signed main() {
	// freopen(".in", "r", stdin);
	// freopen(".out", "w", stdout);
	// ios::sync_with_stdio(0);
	// cin.tie(0), cout.tie(0);
	int t = 1;
	while (t--) {
		init();
		work();
	}
	return 0;
}
```
还有，有没有大佬能解释下为什么 `double` 数组 `memset` 一定要赋成 `0x7f` 才不会挂？一开始赋的 `0x3f` 就过不了

---

