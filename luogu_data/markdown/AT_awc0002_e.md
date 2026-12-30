# AT_awc0002_e お菓子の詰め合わせ

- 难度：提高+/省选−（difficulty=4）
- 标签：二分, 折半搜索 meet in the middle
- 提供者：洛谷
- 时间限制：2000 ms
- 内存限制：1048576 KB
- 题目链接：https://www.luogu.com.cn/problem/AT_awc0002_e

## 题目描述

高桥在一家糖果店里发现了 $N$ 种糖果。第 $i$ 种糖果的价格是 $A_i$ 日元（$1 \leq i \leq N$）。由于每种糖果仅有一件，他对于每种糖果只能选择“买”或“不买”。需要注意的是，不同种类的糖果可能价格相同，但它们仍被认为是不同的糖果。

高桥恰好有 $S$ 日元。为了最大化利用这些钱，他希望购买若干种糖果，使得总价格恰好为 $S$ 日元，且一分钱也不剩。

在从这 $N$ 种糖果中选择 $0$ 个或若干种糖果的所有方法中，求使得所选糖果总价格恰好为 $S$ 日元的方法数。注意，如果没有选任何糖果，则总价格被认为是 $0$ 日元。

## 输入格式

> $N$ $S$  
> $A_1$ $A_2$ $\ldots$ $A_N$

- 第一行包含两个整数 $N$（表示糖果种类数）和 $S$（高桥拥有的钱数），两者用空格隔开。
- 第二行包含 $A_1, A_2, \ldots, A_N$，表示每种糖果的价格，数字之间用空格隔开。

## 输出格式

输出一行，表示选取糖果使其总价格恰好为 $S$ 日元的方法数。

## 样例

### 样例输入 #1

```text
4 10
2 3 5 7
```

### 样例输出 #1

```text
2
```

### 样例输入 #2

```text
6 15
1 2 4 5 8 10
```

### 样例输出 #2

```text
4
```

### 样例输入 #3

```text
10 1000000000000
100000000000 200000000000 300000000000 400000000000 500000000000 600000000000 700000000000 800000000000 900000000000 1000000000000
```

### 样例输出 #3

```text
10
```

## 提示

### 数据范围

- $1 \leq N \leq 40$
- $0 \leq S \leq 10^{12}$
- $1 \leq A_i \leq 10^{12}$
- 所有输入均为整数。

由 ChatGPT 5 翻译

## 题解（共 8 篇，已抓取 8 篇）

### 题解 1：题解：AT_awc0002_e お菓子の詰め合わせ

- 作者：I_do_Cpp（UID 1433656）
- 发布时间：2026-02-13 19:36
- 点赞：3
- 原文链接：https://www.luogu.com.cn/article/907ltifu

## 题目解析
第一眼背包 dp。但是数据范围不允许。

发现 $N$ 很小，考虑暴力 $2^N$。必然超时。  
此时可以考虑分两半暴力，然后合并答案。两边暴力的复杂度是 $O(2^{\frac{N}{2}})$ 的复杂度（省略了常数）。于是只要合并的复杂度比较好是可以考虑这样通过的。

合并时，假设两边答案数组分别叫 $a,b$，将 $b$ 排序，对于每一个 $a_i$，查找能配对的项 $S-a_i$。合并的复杂度 $O(2^{\frac{N}{2}} \times \log(2^{\frac{N}{2}}))$。瓶颈是排序和二分查找。

## 正解代码
```cpp
#include<bits/stdc++.h>
#define int long long
using namespace std;
int w,lst[41]={0};
int dfs(int s,int l,int r,int (&a)[2000000],int j)//给区间 (l,r]，当前的和是s，把和全都填在a里面。j是当前的方案数（也就是a数组填好的长度），返回值是方案总数
{
	if(s>w) return j; 
	if(l==r) //一种方案
	{
		a[j]=s;
		j++;
	}
	else
	{
		j=dfs(s,l+1,r,a,j); //不选这个数
		j=dfs(s+lst[l],l+1,r,a,j); //选这个数
    //这里说明一下，由于都是在a数组上改，所以j是不用加的，因为新的a数组就包含了原来的长度
	}
	return j;
}
signed main()
{
	ios::sync_with_stdio(false);//快速输入
	int n;
	cin>>n;
    cin>>w;
	for(int i=0;i<n;i++)
	{
		cin>>lst[i];
	}
	int larr[2000000]={0},rarr[2000000]={0};
//larr就是题解中的a,rarr就是题解中的b
	int ls=dfs(0,0,n>>1,larr,0);//左边长度
	int rs=dfs(0,n>>1,n,rarr,0);//右边长度
	sort(rarr,rarr+rs); 
	int ans=0;
	for(int i=0;i<ls;i++)
	{
        int r=upper_bound(rarr,rarr+rs,w-larr[i])-rarr;
        int l=lower_bound(rarr,rarr+rs,w-larr[i])-rarr;
        ans+=r-l;
	}
	cout<<ans;
	return 0;
}
```

---

### 题解 2：题解：AT_awc0002_e お菓子の詰め合わせ

- 作者：CommandSR（UID 844860）
- 发布时间：2026-02-13 08:19
- 点赞：1
- 原文链接：https://www.luogu.com.cn/article/k4vr1k41

## Solution

经典 Meet in the middle。

直接做状压复杂度的搜索，枚举每一个取或不取是简单的。发现 $N\le 40$ 考虑折半搜索。

具体地，左半边搜索将所有可以得到的和存入 `map`，右半边搜索查询 `map` 中 $S-s_r$ 的数量计入答案。

复杂度大概是 $2^{\frac{n}{2}}\log n$。

## Code

```cpp
const int N = 45;
int n, s, a[N], ans;
map<int,int> mp;
void DFS1(int u, int o) {
	if (u > (n>>1)) {
		++mp[o];
		return;
	}
	DFS1(u + 1, o + a[u]);
	DFS1(u + 1, o);
}
void DFS2(int u, int o) {
	if (u <= (n>>1)) {
		ans += mp[s-o];
		return;
	}
	DFS2(u - 1, o + a[u]);
	DFS2(u - 1, o);
}
void mian() {
	cin >> n >> s;
	F(i, 1, n) cin >> a[i];
	DFS1(1, 0);
	DFS2(n, 0);
	cout << ans << '\n';
}
signed main() {
	int T = 1; 
	F(_, 1, T) mian();
//	TM
	return 0;
}
```

---

### 题解 3：题解：AT_awc0002_e お菓子の詰め合わせ

- 作者：DrDuck（UID 1517090）
- 发布时间：2026-02-13 08:25
- 点赞：1
- 原文链接：https://www.luogu.com.cn/article/83ia3709

背包 dp，但是容量值域很大。

一个 trick：我们可以开 map 来存下所有合法的状态，每次枚举一个新物品的时候枚举 map 里的所有键值对即可。

这样做状态数是 $O(2^n)$ 量级的，因为每种物品都有选与不选两种情况。

类似折半搜索，这里采取一种折半 dp 的方式。

注意到最后只要回答花 $S$ 元的最大价值，因此我们可以对前 $\lfloor \frac{n}{2} \rfloor$ 个物品跑一次背包，对后 $n - \lfloor \frac{n}{2} \rfloor$ 个物品再跑一次背包。

设 $f_i$ 为第一个背包，$g_i$ 为第二个背包，枚举 $f$ 中所有键值对，答案即为：

$$
\sum_{i} f_i \times g_{S-i}
$$
::::success[CODE]
```cpp
#include<bits/stdc++.h>
#define pii pair<int, int>
#define int long long
#define void inline void 
using namespace std;
const int maxn = 42;
int n, m;
int a[maxn];
map<int, int> f[maxn], g[maxn];
signed main() {
    ios::sync_with_stdio(0);
    cin.tie(0);
    cout.tie(0);
    cin >> n >> m;
    for (int i = 1; i <= n; i++) cin >> a[i];
    f[0][0] = 1;
    for (int i = 1; i <= n / 2; i++) {
        for (pii j : f[i - 1]) {
            f[i][j.first + a[i]] += j.second;
            f[i][j.first] += j.second;
        }
    }
    g[n / 2][0] = 1;
    for (int i = n / 2 + 1; i <= n; i++) {
        for (pii j : g[i - 1]) {
            g[i][j.first + a[i]] += j.second;
            g[i][j.first] += j.second;
        }
    }
    int ans = 0;
    for (pii i : f[n / 2]) {
        ans += i.second * g[n][m - i.first];
    }
    cout << ans;
    return 0;
}
```

::::

---

### 题解 4：题解：AT_awc0002_e

- 作者：ChenHaoQi（UID 1421527）
- 发布时间：2026-02-12 09:22
- 点赞：1
- 原文链接：https://www.luogu.com.cn/article/opzk9n0g

### 题意
有 $N$ 种糖果，每种糖果仅有一颗，可以选择买或不买，求正好用完 $S$ 元的购买方案的数量。

数据范围：$1\le N \le 40,0\le S \le 10^{12},1 \le A_i \le 10^{12}$。

### 解法
::::error[暴力枚举]
由于 $N\le 40$，我们考虑暴力枚举。

容易想到，枚举整个糖果集合的所有子集作为每一种方案，将每一种方案所需的钱数再用 $O(N)$ 的复杂度统计起来，得到最终答案。

这样做的时间复杂度为 $O(2^N\times N)$。非常遗憾，$2^{40}=1099511627776 \approx 1.09 \times10^{12}$，预期得到 TLE。

```cpp line-numbers
#include<iostream>
#include<vector>
#include<algorithm>
using namespace std;
 
#define AWC0002_E 0
const int maxn=40;
long long a[maxn+5];

int main(){
	int n;
	long long s;
	cin>>n>>s;
	for(int i=1; i<=n; i++){
		cin>>a[i];
	}
	long long ans=0;
	for(int mask=0; mask<(1ll<<n); mask++){
		long long sum=0;
		for(int i=0; i<n; i++){
			if(mask>>i&1) sum+=a[i+1];
		}
		if(sum==s) ans++;
	}
	cout<<ans;
	return AWC0002_E;
}
```
::::

::::error[动态规划]
设 $f_{i,j}$ 表示从前 $i$ 种糖果中选，总价恰好为 $j$ 元的方案数。

状态转移方程：

+ 不选第 $i$ 种糖果：$f_{i,j}=f_{i,j}+f_{i-1,j}$
+ 选第 $i$ 种糖果：$f_{i,j}=f{i,j}+f_{i-1,j-A[i]}$

可以发现十分类似背包DP。

这么做的时间复杂度是 $O(N \times S)$，空间复杂度是 $O(N \times S)$，即便压掉第 $1$ 维也有 $O(S)$，都是无法接受的，预期得到 TLE 与 MLE。
```cpp line-numbers
#include<iostream>
#include<vector>
#include<algorithm>
using namespace std;
 
#define AWC0002_E 0
const int maxn=40,maxs=1e12; //可怕，好像直接 CE 了，开太小是 RE
long long a[maxn+5],f[maxs+5];

int main(){
	int n;
	long long s;
	cin>>n;
	cin>>s;
	for(int i=1; i<=n; i++){
		cin>>a[i];
	}
	f[0]=1;
	for(int i=1; i<=n; i++){
		for(int j=s; j>=a[i]; j--){
			f[j]+=f[j-a[i]];
		}
	}
	cout<<f[s];
	return AWC0002_E;
}
```
::::

::::success[折半搜索]{open}
古人云，若在数据范围中见到 $40$，可以考虑折半搜索。

我们将 $N$ 颗糖果分为两个集合，分别有 $\lfloor \frac{N}{2}\rfloor$ 颗糖果和 $N-\lfloor \frac{N}{2}\rfloor$ 颗糖果，以下简写为 $\frac{N}{2}$ 颗糖果。

我们先对每一个集合枚举其所有子集，分别将两个集合子集方案所需的钱数计入两个数组中。这一步的时间复杂度是 $O(2^{\frac{N}{2}} \times{\frac{N}{2}})$。

接下来，如果将两个数组中的值一一配对，统计和为 $S$ 的配对的数量，则时间复杂度又来到了 $O(2^{\frac{N}{2}}\times 2^{\frac{N}{2}})=O(2^N)$。折半搜索如何降低复杂度？首先将其中一个数组排序使其有序，然后对未排序的数组中的每一个 $A_i$ 就可以在另一个有序数组中 **二分查找** 出 $S-A_i$ 的数量。这个数量就是这个 $A_i$ 对答案的贡献。最后我们将每个 $A_i$ 对答案的贡献取和即为答案。

在这个过程中，排序的时间复杂度是 $2^{\frac{N}{2}} \log 2^{\frac{N}{2}}$，整个二分查找过程的时间复杂度也是 $2^{\frac{N}{2}} \log 2^{\frac{N}{2}}$，所以最终的时间复杂度就被降到了  $2^{\frac{N}{2}} \log 2^{\frac{N}{2}}$ 级别。计算一下，$2^{20}\times 20=20971520  \approx 2.09 \times 10^7$，预期得到 [AC](https://atcoder.jp/contests/awc0002/submissions/73188638)。

```cpp line-numbers
#include<iostream>
#include<vector>
#include<algorithm>
using namespace std;

#define AWC0002_E 0
#define left lleft
#define right rright
const int maxn=40;
long long a[maxn+5]; // 注意 long long
vector<long long> left,right;

void meet_in_the_middle(vector<long long> &v,long long *a,int len){
	for(int mask=0; mask<(1<<len); mask++){
		long long sum=0;
		for(int i=0; i<len; i++){
			if(mask&(1<<i)) sum+=a[i];
		}
		v.push_back(sum);
	}
}

int main(){
	int n;
	long long s;
	cin>>n>>s;
	for(int i=1; i<=n; i++){
		cin>>a[i];
	}
	meet_in_the_middle(left,a+1,n/2);
	meet_in_the_middle(right,a+1+n/2,n-n/2);
	sort(right.begin(),right.end());
	long long ans=0;
	for(long long i:left){
		long long k=s-i;
		ans+=upper_bound(right.begin(),right.end(),k)-lower_bound(right.begin(),right.end(),k); // upper_bound 返回第一个大于 k 的地址，lower_bound 返回第一个大于等于 k 的地址，二者相减得到 k 的数量
	}
	cout<<ans;
	return AWC0002_E;
}
```

::::

---

### 题解 5：题解：AT_awc0002_e お菓子の詰め合わせ

- 作者：ryf2011（UID 1151973）
- 发布时间：2026-02-13 08:14
- 点赞：1
- 原文链接：https://www.luogu.com.cn/article/rk6spt31

## 1. 题目思路
题目中 $N \le 40$ 这个条件给了我们启发，我们可以猜想到代码的正确复杂度应该是 $\mathcal O(2^{\frac{N}{2}})$ 的，而相对应的解法就是**折半搜索**。

我们将 $N$ 种糖果分成两半，前一半使用深搜来找出所有可能情况，并把价值所对应的方案数用一个 $\texttt{map}$ 存储；对于后一半，在深搜找出方案后，查找前一半是否有配套的方案，使总价值满足要求。

在搜索过程中记录答案即可。

注意：
- 记录答案时要加上**所有**配套当前方案的**方案数**；
- 代码可能超时，需要加入优化；
- 开 $\texttt{long long}$ 存储变量。

## 2. 代码
注：[代码](https://atcoder.jp/contests/awc0002/submissions/73190980)仅供参考。

```cpp line-numbers
#include<bits/stdc++.h>
using namespace std;
const int max_n=41;
int n;
long long ans;
long long s,a[max_n];
bool vis[max_n];
map<long long,int> mp;
void DFSa(int r,int now,long long sum){
	if(now>r){
		mp[sum]++;
		return;
	}
	//vis[now]=true;
	DFSa(r,now+1,sum+a[now]);
	//vis[now]=false;
	DFSa(r,now+1,sum);
}
void DFSb(int r,int now,long long sum){
	if(now>r){
		if(mp[s-sum]){
			ans+=mp[s-sum];	//答案要加上所有配套的方案数
		}
		return;
	}
	DFSb(r,now+1,sum+a[now]);
	DFSb(r,now+1,sum);
}
inline long long read(){ //快读优化
	long long x=0;
	int f=1;
	char ch=getchar();
	while(ch<'0'||ch>'9'){
		if(ch=='-') f=-1;
		ch=getchar();
	}
	while(ch>='0'&&ch<='9'){
		x=x*10+ch-48;
		ch=getchar(); 
	}
	return x*f;
}
int main(){
	scanf("%d",&n);
	s=read();
	for(int i=1;i<=n;i++){
		a[i]=read();
	}
	DFSa(n/2,1,0); //折半搜索
	DFSb(n,n/2+1,0); //后一半计数
	printf("%lld\n",ans);
	return 0;
}
```

## 3. 后记
更多内容，请移步至：

1. [$\color{red}\texttt{Luogu ryf2011}$](https://www.luogu.com.cn/user/1151973 "点我进入ryf2011")；
2. [$\color{orange}\texttt{cnblogs（博客园） cnblogs2011ryf}$](https://www.cnblogs.com/cnblogs2011ryf)。

---

### 题解 6：题解：AT_awc0002_e お菓子の詰め合わせ

- 作者：CMWabc123（UID 1260931）
- 发布时间：2026-02-23 19:45
- 点赞：0
- 原文链接：https://www.luogu.com.cn/article/avl0qfna

[题目传送门](https://www.luogu.com.cn/problem/AT_awc0002_e)

板子题。

选糖果选或不选，显然可以枚举子集。对于每个子集求和判断。时间复杂度 $O(2^n\times n)$，对于 $n=40$，显然无法通过。

注意到 $n=40$，而 $2^{\frac{n}{2}}$ 正好可以通过。这启发我们使用折半搜索（Meet in the middle）。

我们将其分为两半，先对前一半进行 DFS，然后存储结果后对后一半进行 DFS。时间复杂度 $O(2^{\frac{n}{2}})$。

代码：
```cpp
#include <bits/stdc++.h>
using namespace std;
typedef long long ll;
int n,m;
ll s,a[45],cnt;
map<ll,ll>mp;
void dfs1(int d,ll s) {
	if(d>m) {
		mp[s]++;
		return;
	}
	dfs1(d+1,s+a[d]);
	dfs1(d+1,s);
}
void dfs2(int d,ll s) {
	if(d<=m) {
		cnt+=mp[::s-s];
		return;
	}
	dfs2(d-1,s+a[d]);
	dfs2(d-1,s);
}
int main() {
	cin>>n>>s,m=n/2;
	for(int i=1;i<=n;i++)cin>>a[i];
	dfs1(1,0),dfs2(n,0);
	cout<<cnt;
	return 0;
}
```

---

### 题解 7：题解：AT_awc0002_e お菓子の詰め合わせ

- 作者：stickman_888（UID 1329530）
- 发布时间：2026-02-15 17:13
- 点赞：0
- 原文链接：https://www.luogu.com.cn/article/1gxolqad

# AT_awc0002_e
## 简化题意
有 $N$ 个物品，第 $i$ 个物品的价值是 $A_i$。对于每个物品，我们可以选择拿或者不拿。如果拿，那么总价值就加上 $A_i$。我们求能让总价值为 $S$ 的方案数量。
## 思路
这题的算法是折半搜索。

我们发现，可以将所有物品**分为两部分**。然后对于两部分分别进行**深搜**。

对于第一部分，我们枚举出**所有的方案的价值，并记录下来**。考虑到最多就有 $2 ^ {20}$ 种方案，是不会空间超限的。把所有方案存入一个 `vector` 数组中。

对于第二部分，我们枚举出**所有的方案，并记录不同价值的数量**。即对于所有方案，用 `map` 记录它们的价值。

现在，我们拥有了第一部分的**所有方案价值**，与第二部分的**所有价值数量表格**。

只需要对于第一部分中每个方案，如果这个方案的价值是 $x$，找出在第二部分中价值为 $S - x$ 的方案的数量，并将这些数量记录入答案中即可。

最终输出答案就行了。

最终的时间复杂度约为 $O(2 ^ {\frac{N}{2}})$，对于现在的数据强度不会超时。
::::success[正确代码]
```cpp
#include <bits/stdc++.h>
#define int long long
using namespace std;
int n, s, ans = 0;
int a[50];
bool used[50];
map<int, int> mp;
vector<int> v;
void dfs(int ed, int u, int cnt)//第一次深搜：枚举所有方案的价值 
{
	if(cnt > s)
		return;
	for(int i = u;i <= ed;i ++)
	{
		if(!used[i])
		{
			used[i] = 1;
			v.push_back(cnt + a[i]);//加入方案 
			dfs(ed, i, cnt + a[i]);
			used[i] = 0;
		}
	}
}

void dfs2(int u, int cnt)//第二次深搜：枚举所有价值的数量 
{
	mp[cnt] ++;//数量增加 
	if(cnt == s)//特判：直接是答案了 
	{
		ans ++;
		return;
	}
	if(cnt > s)
		return;
	for(int i = u;i <= n;i ++)
	{
		if(!used[i])
		{
			used[i] = 1;
			dfs2(i, cnt + a[i]);
			used[i] = 0;
		}
	}
}
signed main()
{
	cin >> n >> s;
	for(int i = 1;i <= n;i ++)
		cin >> a[i];
	dfs(n / 2, 1, 0);//分成两半进行深搜 
	dfs2(n / 2 + 1, 0);
	for(int i = 0;i < v.size();i ++)
		if(mp.count(s - v[i]))//记录答案 
			ans += mp[s - v[i]];
	
	cout << ans << endl;
	return 0;
}
```
::::

---

### 题解 8：题解：AT_awc0002_e お菓子の詰め合わせ

- 作者：#SUSPENDED#（UID 1029225）
- 发布时间：2026-02-18 20:59
- 点赞：1
- 原文链接：https://www.luogu.com.cn/article/dfwh9nuw

## 思路
最直接的想法是枚举所有子集，检查总价是否为 $s$。但 $n$ 最大为 $40$，子集总数 $2^{40}\approx 1.1\times 10^{12}$，无法在时限内完成。

观察到 $n$ 虽然大，但 $40$ 恰好可以用 $\text{MITM}$（折半搜索） 的范围。将集合分成左右两部分，每部分最多 $20$ 个元素，分别枚举所有子集，得到两个和列表。然后对于左半部分每个子集和 $x$，我们需要知道右半部分有多少个子集和等于 $s-x$。将右半部分的和排序并压缩成（值，出现次数）的形式，就可以用二分查找快速计数。

这样总时间复杂度为 $O(2^{n/2}\cdot\log 2^{n/2})\approx O(2^{n/2}\cdot n)$，对于 $n=40$ 可以轻松过。
## 步骤
1. 将原数组分成前后两半，大小分别为 `l=n/2` 和 `r=n-l`。
2. 用位掩码枚举左半部分所有子集，计算每个子集的和，只保留不超过 $s$ 的（因为超过 $s$ 不可能与另一半凑成 $s$），存入数组 `L`。
3. 同样枚举右半部分所有子集，得到和数组 `R`，也只保留不超过 $s$ 的值。
4. 对 `R` 排序，并压缩成 $\text{(值, 出现次数)}$ 的列表 `f`。
5. 遍历 `L` 中的每个和 $x$，令 $y=s-x$。若 $y<0$ 则跳过；否则在 `f` 中二分查找 $y$，若存在则将其出现次数累加到答案。

注意：空子集（什么也不选）对应和为 $0$，被自动包含在枚举中，因此当 $s=0$ 时能正确统计。
## 代码
```cpp
#include<bits/stdc++.h>
using namespace std;
typedef long long ll;
ll n,s,ans;
int main(){
	cin>>n>>s;
	vector<ll> a(n),L,R;
	for(ll i=0;i<n;i++)cin>>a[i];
	ll mid=n/2,l=mid,r=n-mid;
	for(ll u=0;u<(1<<l);u++){
		ll sum=0;
		for(ll i=0;i<l;i++)if(u>>i&1)sum+=a[i];
		if(sum<=s)L.push_back(sum);
	}
	for(ll u=0;u<(1<<r);u++){
		ll sum=0;
		for(ll i=0;i<r;i++)if(u>>i&1)sum+=a[mid+i];
		if(sum<=s)R.push_back(sum);
	}
	sort(R.begin(),R.end());
	vector<pair<ll,ll>> f;
	for(ll v:R){
		if(f.empty()||f.back().first!=v)f.push_back({v,1});
		else f.back().second++;
	}
	for(ll x:L){
		ll y=s-x;
		if(y<0)continue;
		auto it=lower_bound(f.begin(),f.end(),make_pair(y,0));
		if(it!=f.end()&&it->first==y)ans+=it->second;
	}
	cout<<ans;
	return 0;
}
```
时间复杂度约为 $O(2^{n/2} \cdot n)$，能过。

---

