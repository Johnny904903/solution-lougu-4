# AT_arc201_b [ARC201B] Binary Knapsack

- 难度：提高+/省选−（difficulty=5）
- 标签：贪心, 进制
- 提供者：洛谷
- 时间限制：2000 ms
- 内存限制：1048576 KB
- 题目链接：https://www.luogu.com.cn/problem/AT_arc201_b

## 题目描述

有 $N$ 个物品，第 $i$ 个物品重量为 $2^{X_i}$，价值为 $Y_i$。

你可以从中选择任意多个重量之和不超过 $W$ 的物品，求它们价值之和的最大值。

多组数据。

## 输入格式

多组数据。第一行一个整数 $T(1\le T\le10^5)$，表示数据组数。

对于每组数据，第一行两个整数 $N,W(1\le N\le 2\times 10^5,1\le W\le 10^{18})$。\
接下来 $N$ 行，每行两个整数 $X_i,Y_i(0\le X_i<60,1\le Y_i\le 10^9)$。

保证单个测试点内 $\sum N\le 2\times 10^5$。

## 输出格式

对于每组数据，输出一行一个整数表示答案。

## 样例

### 样例输入 #1

```text
3
4 16
0 3
3 2
4 5
3 4
1 576460752303423487
59 1000000000
15 23752394551518
42 457687868
42 527769950
41 336200204
42 555090674
32 452384
42 697175056
38 62269946
39 24293218
40 214670437
37 6306990
39 103832403
41 205334902
37 20326312
35 4723060
42 176783630
```

### 样例输出 #1

```text
7
0
3102936938
```

## 提示

**样例解释**

对于第一组数据，我们选择物品 $1$ 和物品 $4$，重量之和为 $1+8=9\le 16$，价值之和为 $3+4=7$。

对于第二组数据，注意你可以不选择任何物品。

## 题解（共 17 篇，已抓取 17 篇）

### 题解 1：题解 [ARC201B] Binary Knapsack

- 作者：zhangbo1000（UID 760291）
- 发布时间：2025-06-25 13:13
- 点赞：18
- 原文链接：https://www.luogu.com.cn/article/zpqu7b7t

首先考虑一个更强的限制：如果我们要求花费恰好 $W$，问题如何呢？

首先观察到，对于价格相同的物品，问题是有贪心性质的，而价格的种类是 $O(\log W)$ 的，从这一点下手。

当 $W$ 为奇数时，我们贪心的选择价格为 $1$ 的价值最大的物品，然后去掉这件物品并使 $W\gets W-1$，就转化为了 $W$ 为偶数（选择这件物品一定不劣，因为 $W$ 为奇数意味着价格为 $1$ 的物品一定要选的）。

当 $W$ 为偶数时，价格为 $1$ 的物品一定选偶数件（可以为 $0$ 件。），根据贪心策略，我们可以把价格为 $1$ 的物品按价值从小到大两两配对为价格为 $2$ 的物品。此时 $W$ 为偶数，价格最低的物品价格为 $2$，价格还全是 $2$ 的幂，我们可以把 $W$ 以及所有物品价格都除以 $2$（不用真除，可以打个标记什么的。）。

使用优先队列维护每种价格的物品，则上述过程为 $O(N\log N+\log N\log W)$。

但是我们要的是不超过 $W$，不是恰好 $W$，上面的分类好像有点不成立了。

如何把“不超过 $W$”转化为“恰好 $W$”呢？很简单，我们给每种价格的物品都加上一件价值为 $0$ 的就行（这样没用完的钱可以视为购买了价值为 $0$ 的物品。）。

然后就做完了。

[代码和评测记录。](https://atcoder.jp/contests/arc201/submissions/67036246)

---

### 题解 2：题解：AT_arc201_b [ARC201B] Binary Knapsack

- 作者：Amidst（UID 495469）
- 发布时间：2025-12-03 08:57
- 点赞：11
- 原文链接：https://www.luogu.com.cn/article/mnygoheo

## 思路

简单贪心题。

从低到高考虑每一位。

如果二进制下 $W$ 的当前位为 $1$，则取最大价值的物品，因为不取会比取了更劣。

我们发现下一位的贡献可以来自这一位，发现在下一位取可以选择取两个这一位物品，所以我们可以按照大小将这一位物品的价值两两合并，放到上一位。

这样做的正确性是显然的：取到第 $i$ 位时，必然有能使其价值最大的物品组合，且这一位的选择不会影响下一位的最优策略。

## 代码

```cpp
#include <bits/stdc++.h>
//#include <bits/extc++.h>
#define int long long
#define INLINE inline __attribute__((always_inline))
#define __BEGIN_MULTITEST__ \
	signed T; \
	cin>>T; \
	while(T--) \
	{
#define __END_MULTITEST__ }
using ll=long long;
using ull=unsigned long long;
using i128=__int128;
using namespace std;
//using namespace __gnu_cxx;
//using namespace __gnu_pbds;
const int N=2e5+5,L=60;
int n,w;
basic_string<int> vec[L];
signed main()
{
	cin.tie(nullptr)->sync_with_stdio(false);
	__BEGIN_MULTITEST__
	cin>>n>>w;
	for(int i=0;i<L;i++)
		vec[i].clear();
	for(int i=1;i<=n;i++)
	{
		int x,y;
		cin>>x>>y;
		vec[x].push_back(y);
	}
	int ans=0;
	for(int i=0;i<L;i++)
	{
		vec[i].push_back(0);
		sort(vec[i].begin(),vec[i].end(),greater<>());
		if(w&(1ll<<i))
		{
			ans+=vec[i][0];
			vec[i].erase(0,1);
		}
		if(i<L-1)
		{
			for(int j=1;j<(int)vec[i].size();j+=2)
				vec[i+1].push_back(vec[i][j]+vec[i][j-1]);
			if(vec[i].size()&1)
				vec[i+1].push_back(vec[i].back());
		}
	}
	cout<<ans<<'\n';
	__END_MULTITEST__
	return 0;
}
```

---

### 题解 3：题解：AT_arc201_b [ARC201B] Binary Knapsack

- 作者：RainRecall（UID 761125）
- 发布时间：2025-06-23 22:24
- 点赞：7
- 原文链接：https://www.luogu.com.cn/article/nv4yd5ty

~~虽然我减了很多分，但是不得不说这场题目还是很有质量的。~~

这个问题一看很经典：所有物品重量全是二的次幂的 $01$ 背包问题。但是我们的 dp 做法大概是不能迁移了，考虑是否可以从贪心等思路入手。

发现还是困难，所以先从简单情形考虑，比如重量只有 $1$ 的情况，这太简单了，我们直接排个序就好了啊！

那我如果只有 $1$ 和 $2$ 怎么办呢？仿照刚才的先对 $1$ 和 $2$ 内部排序。如果我 $w$ 是奇数，那我必定要拿走一个 $1$，我们可以拿走价值最大的 $1$，那么这个时候 $w$ 肯定是偶数了，那我每次要拿 $1$ 就要两个两个拿。哎？我可以把一对 $1$ 合并起来啊！那么这个合并显然是把价值第 $2k-1,2k$ 大（$k$ 为正整数）的合起来最优了（如果最后多出来一个就单独开一个），然后就转化为了全是 $2$ 的情况，排序一下就解决了！

然后其实你就做完了，因为你发现你前面的过程做了一个将全 $1,2$ 转化为全 $2$ 的过程。仿照此过程，我们直接从低到高遍历第 $i$ 个二进制位，如果这一位是 $1$ 就拿走这一位价值最大的，否则不拿。然后从大到小两两合并，加入到下一位的物品中。

该算法时间复杂度为 $O(n\log n+\log V)$，可以通过此题。


```cpp
#include<bits/stdc++.h>
#define int long long
#define N 200005
using namespace std;
int T,n,w,x[N],y[N],a[62][N],len[62],ans;
int cmp(int x,int y){
	return x>y;
}
signed main(){
	cin>>T;
	while(T--){
		cin>>n>>w;ans=0;
		for(int i=0;i<=61;++i)len[i]=0;
		for(int i=1;i<=n;++i){
			cin>>x[i]>>y[i];
			a[x[i]][++len[x[i]]]=y[i];
		}
		for(int i=0;i<=60;++i){
			if(!len[i])continue;
			sort(a[i]+1,a[i]+len[i]+1,cmp);
			int st=1;
			if((w>>i)&1)ans+=a[i][1],st=2;
			while(st<=len[i]-1)a[i+1][++len[i+1]]=a[i][st]+a[i][st+1],st+=2;
			if(st==len[i])a[i+1][++len[i+1]]=a[i][st];
		}
		cout<<ans<<'\n';
	}
	return 0;
}
```

---

### 题解 4：题解：AT_arc201_b [ARC201B] Binary Knapsack

- 作者：born_to_sun（UID 1030875）
- 发布时间：2025-06-25 15:28
- 点赞：6
- 原文链接：https://www.luogu.com.cn/article/d4ykp6sz

提供一个无脑暴力背包做法。

前置知识 [LOJ 珠宝](https://loj.ac/p/6039)。

暴力背包 dp 复杂度是 $n^2$ 的，肯定不行。

我们发现重量相等的物品如果选 $i$ 个，必然是从大往小选，这意味着贡献函数 $f_i$ 是凸的，dp 转移等价于 dp 数组和 $f$ 做卷积。

这个问题属于凸函数和单调函数做卷积，具有决策单调性，直接分治即可。

时间复杂度 $O(n\log n\log V)$。
```cpp
#include<bits/stdc++.h>
using namespace std;
#define int long long
using pii=pair<long long,long long>;
const int N=2e5+5;
const int inf=1e18;
vector<int> a[66];
int c0[N];
int c1[N];
int f[66][2][N];
int n,m;
void dp(int l,int r,int p1,int p2,int *g,int *h,int *a){
	if(p1>p2||l>r) return;
	int mid=(l+r)>>1;
	pii p={-inf,0};
	for(int i=min(mid,p2);i>=p1&&mid-i<=n;i--) p=max(p,{a[mid-i]+g[i],i});
	h[mid]=p.first;
	dp(l,mid-1,p1,p.second,g,h,a);
	dp(mid+1,r,p.second,p2,g,h,a);
}
int aa[N];
void solve(){
	for(int i=0;i<66;i++){
		memset(f[i][0],0,sizeof(int)*(n+1));
		memset(f[i][1],0,sizeof(int)*(n+1));
	}
	for(int i=0;i<=60;i++){
		sort(a[i].begin(),a[i].end(),greater<int>());
		for(int j=1;j<(int)a[i].size();j++) a[i][j]+=a[i][j-1];

		int len=0;
		for(auto x:a[i]) aa[++len]=x;
		for(int i=len+1;i<=n;i++) aa[i]=aa[i-1];

		for(int i=0;i<=n;i++) c0[i]=c1[i]=0;
		dp(0,n,0,n,(i? f[i-1][0]: f[65][0]),c0,aa);
		dp(0,n,0,n,(i? f[i-1][1]: f[65][0]),c1,aa);
		int o=(m>>i)&1;
		if(o){
			for(int j=0;j<=n;j++){
				f[i][0][j>>1]=max(c0[j],f[i][0][j>>1]);
				f[i][1][j>>1]=max(c1[j],f[i][1][j>>1]);
				f[i][0][(j+1)>>1]=max(c1[j],f[i][0][(j+1)>>1]);
			}
		}
		else{
			for(int j=0;j<=n;j++){
				f[i][0][(j+1)>>1]=max(c0[j],f[i][0][(j+1)>>1]);
				f[i][1][j>>1]=max(c1[j],f[i][1][j>>1]);
				f[i][1][j>>1]=max(c0[j],f[i][1][j>>1]);
			}
		}
		for(int j=1;j<=n;j++){
			f[i][0][j]=max(f[i][0][j],f[i][0][j-1]);
			f[i][1][j]=max(f[i][1][j],f[i][1][j-1]);
		}
	}
	cout<<f[60][0][0]<<"\n";
}
signed main(){
	int T;cin>>T;
	while(T--){
		for(int i=0;i<=60;i++) a[i].clear();
		cin>>n>>m;
		for(int i=1;i<=n;i++){
			int x,y;cin>>x>>y;
			a[x].push_back(y);
		}
		solve();
	}
	return 0;
}
```

---

### 题解 5：题解：AT_arc201_b [ARC201B] Binary Knapsack

- 作者：thousands_of_years（UID 907667）
- 发布时间：2025-06-23 08:18
- 点赞：7
- 原文链接：https://www.luogu.com.cn/article/5f88541q

我们考虑贪心，因为物体权重是 $2^i$，所以一个物体权重为$2^{i+1}$ 可以用 两个物体权重为 $2^i$ 合成，而权重大物体又不能向下分解，我们考虑从最低位向上推进。

如果当前位有空位，选择当前选项最优的后删除，否则不管，然后从价值高低排序，每次将当前经过的两项合并成一项，最后若单独剩下一个，直接传上去。容易发现合并的个数最多为 $2\times n$ 个。

[AC code](https://atcoder.jp/contests/arc201/submissions/67006583)

```cpp
#include<bits/stdc++.h>
using namespace std;
#define int long long
const int N=1e6+9;
vector<int> vv[64];
signed main()
{
	int T;
	cin>>T;
	while(T--)
	{
		int n,w,ans=0;
		cin>>n>>w;
		for(int i=1;i<=n;i++)
		{
			int x,y;
			cin>>x>>y;
			vv[x].push_back(y);
		}
		for(int i=0;i<60;i++)
		{
			sort(vv[i].begin(),vv[i].end());
			if(w&(1ll<<i))
			{
				if(!vv[i].empty()){
					ans+=vv[i][vv[i].size()-1];
					vv[i].pop_back();
				}
			}
			int sum=0;
			for(int k=vv[i].size()-1,j=1;k>=0;k--,j=j^1)
			{
				sum+=vv[i][k];
				if(j==0)
					vv[i+1].push_back(sum),sum=0;
			}
			if(sum)
				vv[i+1].push_back(sum);
			vv[i].clear();
		}
		vv[60].clear();
		cout<<ans<<endl;
	}
}
```

---

### 题解 6：题解：AT_arc201_b [ARC201B] Binary Knapsack

- 作者：OneWan（UID 621382）
- 发布时间：2025-06-23 10:49
- 点赞：4
- 原文链接：https://www.luogu.com.cn/article/z5df1wv9

# 简要题意

$n$ 个物品，第 $i$ 个物品的重量为 $2^{x_i}$，价值为 $y_i$，每个物品只有一个，问在重量不超过 $w$ 的情况下所能取得的价值的最大值。

# 题解

首先重量和价值都比较大，显然不可以直接背包dp。

然后可以知道，当两个物品的重量相同时，可以合并成一个物品（重量和价值均相加）。

因为重量是二的次幂，所以考虑按位枚举，因为物品合并时，重量是变大的，所以从低位到高位枚举，当二进制这一位为 $1$ 时，选取价值最高的物品。然后将这个重量的所有物品进行两两合并（单个物品可以视为与价值为 $0$ 的物品合并），即可求出最大价值。

# 代码

```cpp
#include <bits/stdc++.h>
using namespace std;

using i64 = long long;

void solve() {
	int n;
	i64 w;
	cin >> n >> w;
	array<multiset<i64>, 64> st;
	for (int i = 0 ; i < n ; i++) {
		i64 x, y;
		cin >> x >> y;
		st[x].insert(y);
	}
	i64 ans = 0;
	for (int i = 0 ; i <= 60 ; i++) {
		if (w >> i & 1) {
			if (!st[i].empty()) {
				i64 k = *rbegin(st[i]);
				ans += k;
				st[i].extract(k);
			}
		}
		if (st[i].size() & 1) {
			st[i].insert(0);
		}
		while (!st[i].empty()) {
			i64 k1 = *rbegin(st[i]);
			st[i].extract(k1);
			i64 k2 = *rbegin(st[i]);
			st[i].extract(k2);
			st[i + 1].insert(k1 + k2);
		}
	}
	cout << ans << "\n";
}  

int main() {
    ios::sync_with_stdio(false);
    cin.tie(0);
    cout.tie(0);
	int T = 1;
	cin >> T;
	while (T--) {
		solve();
	}
	return 0;
}
```

---

### 题解 7：AT_arc201_b [ARC201B] Binary Knapsack 题解

- 作者：Zskioaert1106（UID 1072502）
- 发布时间：2026-06-06 14:22
- 点赞：3
- 原文链接：https://www.luogu.com.cn/article/e8dh92hm

题目传送门：[AT_arc201_b [ARC201B] Binary Knapsack](https://www.luogu.com.cn/problem/AT_arc201_b)

### 题目分析

对于 $W$ 每个为 $1$ 的位 $i$，可以选一个重量为 $2^i$ 的物品，那肯定选价值最大的。

至于剩下的物品，两个 $2^i$ 可以合成一个 $2^{i+1}$，在新的位继续发光发热。

（合成时将最大和次大、第三和第四、……、以及最后一个自成一组合并是不劣的，因为高位的选择一定不会选单个）

那么从低到高枚举每位，将所有当前天然及合成的物品按升序排序，然后接着处理即可。

### 代码实现

```cpp
#include<bits/stdc++.h>
using namespace std;
int T,n,t[60];
long long w,ans;
vector<long long>v[60];
bool cmp(long long a,long long b){
	return a>b;
}
int main(){
    ios::sync_with_stdio(0),cin.tie(0),cout.tie(0);
    cin>>T;
    while(T--){
    	ans=0;
    	cin>>n>>w;
    	while(n--){
    		int x,y;
    		cin>>x>>y;
    		v[x].push_back(y);
		}
		for(int i=0;i<60;i++){
			if(v[i].empty())continue;
			sort(v[i].begin(),v[i].end(),cmp);
			if(w>>i&1){
				ans+=v[i][0];
				t[i]=1;
			}
			else t[i]=0;
			if(i<59)for(int j=t[i];j<v[i].size();j+=2){
				if(j==v[i].size()-1)v[i+1].push_back(v[i][j]);
				else v[i+1].push_back(v[i][j]+v[i][j+1]);
			}
			v[i].clear();
		}
		cout<<ans<<'\n';
	}
    return 0;
}
```

[AC on AT](https://atcoder.jp/contests/arc201/submissions/76418154)。

---

### 题解 8：题解：AT_arc201_b [ARC201B] Binary Knapsack

- 作者：LastKismet（UID 911438）
- 发布时间：2025-06-23 08:42
- 点赞：4
- 原文链接：https://www.luogu.com.cn/article/661yxrbk

# Sol
实际上和背包并无关系。

为了简易，我们想办法使得最后只需要考虑取 $w$ 体积的情况，这个可以通过对每一位加一些无价值节点实现。

考虑从低位往高位依次计算。先考虑这一位内，若 $w$ 这一位为 $1$，那么能取，直接取最大的即可。否则这一次是不能取的。

剩下没用过的节点需要转移到更高一位，由于更高一位的一体积相当于当前位的两体积，因此我们需要给当前位所有元素两两打包。显然从大到小依次打包最优。

于是这道题就贪心完了。

# Code
```cpp
int n;ll m;
vec<ll> v[B];
ll ans;

inline void Main(){
	read(n,m);
	rep(i,0,61)v[i].clear();
	rep(i,1,n){
		int x,y;read(x,y);
		v[x].pub(y);
	}
	int b=-1;
	ans=0;
	while(m){
		++b;
		v[b].pub(0),v[b].pub(0);
		sort(v[b].begin(),v[b].end());
		if(m&1)ans+=v[b].back(),v[b].pob();
		for(int j=v[b].size()-1;j>=1;j-=2)v[b+1].pub(v[b][j]+v[b][j-1]);
		m>>=1;
	}
	put(ans);
}
```

---

### 题解 9：题解：AT_arc201_b [ARC201B] Binary Knapsack

- 作者：ylch（UID 759881）
- 发布时间：2025-08-16 23:38
- 点赞：2
- 原文链接：https://www.luogu.com.cn/article/vtnkvi9g

这道题本来是背包，但数据范围显然把 dp 直接排除在外。这种最优化问题除了 dp 之外做法就只剩贪心了。

考虑怎样取数最优，显然要在价值尽可能大的同时让总容量尽可能接近 $W$（充分利用空间）。

因为二的幂次可以通过二进制凑成所有的数字，不妨先尝试使答案总容量就**等于 $W$**。

对 $W$ 进行二进制拆分，这样就可以知道哪些 $2^{X_i}$ 可以被直接使用，对所有 $(X_i,Y_i)$ 我们肯定先拣着 $Y_i$ 大的 $X_i$ 用。但当位为 $0$ 或价值太小的 $X_i$ 就真的没用丢掉吗？也不是，因为两个相同指数的二的幂次还能凑成更高的幂次：$2^x+2^x=2^{x+1}$。

一顿头脑风暴过后，我们可以总结出本题的做法了：二进制拆分 $W$，对于当位为 $1$ 的 $X_i$ 中挑 $Y_i$ 最大的使用，剩下的按照价值降序两两合并成一个新的物品：$(2^{X_i+1},Y_i+Y_j)$ 等待下一轮继续操作即可。

如果凑不够两对就补一个价值为 $0$ 的对象 $(X_i,0)$ 合并上去，因为价值为零不影响，所以理论上我们可以补充无限个上去。

实现可以开 $60$ 个优先队列（默认大根堆），实现极其简洁且美观。由于合并次数是 $\log$ 级别的，所以总时间复杂度大概是 $O((N + \log W) \log N)$。

```cpp
#include <bits/stdc++.h>
using namespace std;
typedef long long ll;

void solve()
{
	ll n, w; cin >> n >> w;
	priority_queue<ll> Q[65]; // 优先队列里存的是Y[i]
	for(int i = 0; i < 65; i ++) Q[i].push(0); // 避免RE，都放一个0进去
	for(int i = 1; i <= n; i ++){
		ll x, y; cin >> x >> y;
		Q[x].push(y);
	}
	ll ans = 0;
	for(int i = 0; i <= 60; i ++){
		if(w >> i & 1){
			ans += Q[i].top(); Q[i].pop(); // 统计答案
		}
		while(Q[i].size() > 1){
			ll a = Q[i].top(); Q[i].pop(); // 价值降序合并
			ll b = Q[i].top(); Q[i].pop();
			Q[i + 1].push(a + b);
		}
		if(!Q[i].empty()){
			Q[i + 1].push(Q[i].top() + 0); // 合并上一个价值0，凑数
		}
	}
	cout << ans << '\n';
}

signed main()
{
	ios :: sync_with_stdio(false), cin.tie(nullptr), cout.tie(nullptr);
	int T; cin >> T;
	while(T --) solve();
	return 0;
}
```

[提交记录](https://atcoder.jp/contests/arc201/submissions/68589489)。

---

### 题解 10：题解：AT_arc201_b [ARC201B] Binary Knapsack

- 作者：TLE_AK（UID 788951）
- 发布时间：2025-06-28 23:25
- 点赞：2
- 原文链接：https://www.luogu.com.cn/article/227x1ctw

好题，把一位复健选手的思维拷打了一顿（  
比起怎么做，这题更像是**怎么想**，所以我会重点讲思路方面。
### 思路
我们最开始时会快速发现这是一个背包问题，但是 $N$ 与 $W$ 特别大，显然不是板子。  
观察到物品的重量都是 $2^k$，此时如果在想 dp 会很难想，所以考虑贪心。  
我们都知道，重量一样时贪心显然正确，启示我们向小范围想，考虑重量为 $1,2$ 的情况：
- 对于一个重量为 $1$ 的物品（后文称作小物品），价值越大越好。
- 对于一个重量为 $2$ 的物品（后文称作大物品），可能被两个小物品替代，也有可能直接产生贡献。

我们发现将两个小物品拼成大物体后，选择这个新的大物品等于选这两个小物体，我们可以把它们合并。  
但我们可能留下 $1$ 的空间，那么先拿价值最大的小物品布上，再选剩余合并与原来的大物体。

然后我们发现这种东西可以拓展到更大的情况，我们每次拿个堆（求最大价值）合并重量 $2^{i-1}$ 的物品为重量 $2^i$ 的物品，贪心选价值高的散块与整块（最后取）即可。
### 代码
[AC](https://atcoder.jp/contests/arc201/submissions/67169089)

最后膜拜 ShanQing 大佬给我讲解了本题思路!

---

### 题解 11：AT_arc201_b [ARC201B] Binary Knapsack 题解

- 作者：_•́へ•́╬_（UID 90693）
- 发布时间：2025-06-26 21:52
- 点赞：2
- 原文链接：https://www.luogu.com.cn/article/4ps8pbdf

## 思路

对于某个特定重量，如果选择了若干个物品，那么一定是价值最大的这么多个，所以先排序。

设 $f[i][j]$ 表示重量限制为 $j\times 2^i$，只选重量不超过 $2^i$ 的物品，得到的最大价值。其中，$0\leq i\leq 61$，$0\leq j\leq n$。$p[i][j]$ 表示 $f[i][j]$ 取到最大值时，重量为 $2^i$ 的物品取了多少个，即决策点。

显然随着 $j$ 的增加，$p[i][j]$ 不减。直接转移即可。复杂度 $\mathcal O(n\log w)$。

## implementation

```cpp
#include<stdio.h>
#include<vector>
#include<algorithm>
#define int long long
using namespace std;
inline char nc()
{
	static char*l,*r,buf[99999];
	return l==r&&(r=(l=buf)+fread(buf,1,99999,stdin),l==r)?EOF:*l++;
}
inline void read(int&x)
{
	char c=nc();for(;c<'0'||'9'<c;c=nc());
	for(x=0;'0'<=c&&c<='9';x=(x<<3)+(x<<1)+(c^48),c=nc());
}
int t,n,w,s[66][200009],f[66][200009],p[66][200009];vector<int>a[66];
struct __readt__{inline __readt__(){read(t);}}_readt___;
inline int get(int i,int j,int k)
	{return s[i][k]+(i?f[i-1][min((j-k<<1)+(w>>i-1&1),n)]:0);}
main()
{
	read(n);read(w);for(int i=0;i<66;a[i++].clear());
	for(int i=n,x,y;i--;read(x),read(y),a[x].emplace_back(y));
	for(int i=0;i<66;sort(a[i].begin(),a[i].end()),++i);
	for(int i=0;i<=61;++i)
	{
		for(int j=1;j<=a[i].size();++j)
			s[i][j]=s[i][j-1]+a[i][a[i].size()-j];
		for(int j=a[i].size()+1;j<=n;s[i][j]=s[i][j-1],++j);
		f[i][0]=get(i,0,0);
		for(int j=1;j<=n;++j)
		{
			p[i][j]=p[i][j-1];
			f[i][j]=get(i,j,p[i][j]);
			for(;p[i][j]<j&&f[i][j]<get(i,j,p[i][j]+1);++p[i][j],
				f[i][j]=get(i,j,p[i][j]));
		}
	}
	printf("%lld\n",f[61][0]);
	nxt:if(--t)main();
}
```

---

### 题解 12：本文比较意识流

- 作者：Aegleseeker_（UID 736658）
- 发布时间：2026-07-10 18:01
- 点赞：1
- 原文链接：https://www.luogu.com.cn/article/9jqua52u

该反思一下为啥没做出来了。

很容易想到从「用两个重量为 $2^X$ 的物品拼出来一个重量为 $2^{X+1}$ 的物品」入手。具体来说，在处理 $2^X$ 这位时，可以将 $2^{X-1}$ 的物品按价值大小顺序两两配对拼成 $2^X$ 的物品。但我们不确定这一位要选多少物品，也无法处理多个重量更小的物品拼出来 $2^X$ 的情况。

接下来该怎么思考？

不妨钦定恰好拼出 $W$。注意到最低位为 $1$ 时选 $2^0$ 中价值最大的物品一定不劣，随后这位变成 $0$，那么 $2^0$ 的物品一定是一次性选两个，且按照价值大小顺序两两配对的选一定不劣。注意到此时如果把这两个物品看成一个 $2^1$ 的物品，那问题的规模就从 $[0,60]$ 变成了 $[1,60]$！

看起来很有前途。仔细思考下，大概能感受出来我们要编一个由低位至高位的贪心。从低到高枚举，维护当前位的所有物品，判掉当前位 $W$ 为奇数的情况后，将所有物品按价值排序后两两配对合并到下一位里即可。归并或者直接排序咋写都行，$1/2$ 只 $\log$，都可过。

做到这里差不多就已经赢了，接下来只差最后一步，即如何从「恰好」转换成「至多」。显然只需插入 $\inf$ 个价值为 $0$ 的 $2^{[0,60]}$ 物品即可，带来的影响就是两两配对时如果有物品落单了，可以和价值为 $0$ 的物品匹配。做完了。

```cpp
#include<bits/stdc++.h>
using namespace std;
const int N=2e5+5;
long long n,w;
vector<long long> p[65];
int main(){
	ios::sync_with_stdio(false);
	cin.tie(0);
	int T;
	cin>>T;
	while(T--){
		cin>>n>>w;
		for(int i=0;i<=60;i++) p[i].clear();
		for(int i=1;i<=n;i++){
			long long x,y;
			cin>>x>>y;
			p[x].push_back(y);
		}
		for(int i=0;i<60;i++) sort(p[i].begin(),p[i].end());
		long long ans=0;
		for(int i=0;i<60;i++){
			if((w>>i)&1){
				long long x=(!p[i].size()?0:p[i].back());
				ans+=x;
				if(p[i].size()) p[i].pop_back();
			}
			for(int j=p[i].size()-1;j>=1;j-=2) p[i+1].push_back(p[i][j]+p[i][j-1]);
			if(p[i].size()%2) p[i+1].push_back(p[i][0]);
			sort(p[i+1].begin(),p[i+1].end());
		}
		cout<<ans<<'\n';
	}
	return 0;
}
```

---

### 题解 13：题解：AT_arc201_b [ARC201B] Binary Knapsack

- 作者：SFlyAer（UID 489890）
- 发布时间：2025-06-24 21:22
- 点赞：1
- 原文链接：https://www.luogu.com.cn/article/lthibmis

因为是 $2^x$ 的重量，发现 $2^{x-1}+2^{x-1}=2^x$，即两个可以合成一个。从小到大考虑，把没有用上的合并，贪心即可。

```cpp
for (int i=1; i<=n; i++){
    cin>>x[i]>>y[i];
    g[x[i]].push_back(y[i]);
}
ll ans=0;
for (int i=0; i<=60; i++){
    g[i].push_back(0);
    sort(g[i].begin(),g[i].end());
    if (w>>i&1) ans+=g[i].back(),g[i].pop_back();
    for (int j=(int)g[i].size()-1; j-1>=0; j-=2){
        g[i+1].push_back(g[i][j]+g[i][j-1]);
    }
}
```

---

### 题解 14：题解：AT_arc201_b [ARC201B] Binary Knapsack

- 作者：KMYC（UID 1428495）
- 发布时间：2025-11-24 15:19
- 点赞：0
- 原文链接：https://www.luogu.com.cn/article/4zb6au7u

__距 NOIP2025 还剩 4 天。__

注意到值域特别大，背包不可做。

又注意到价格的种类只有不到 $60$ 种，对于同一种价格，我们肯定希望买到价值最高的，所以可以贪心。关于 $2$ 的幂的题目不妨考虑拆位，按 $W$ 的从低到高的二进制位考虑，如果这一位是 $1$ 那么必须要买一件（不买前后都补不上不就浪费了），除非没有，贪心地选价值最高的那件，如果这一位是 $0$ 那么就什么都不做（选不了）。

第 $i$ 位如果考虑完了，那么如果还想选重量为 $2^i$ 的物品就必须选偶数件，因为前面的已经考虑完不会再选（这样保持无后效性），后面也没法把这个空补上。

所以剩下来的重量为 $2^i$ 的物品可以两两合并~~超级拼装！~~，扔到下一位去，视为一件重量为 $2^{i+1}$ 的物品。

两两合并也是贪心地合并，即价值第 $1$ 大的物品和价值第 $2$ 大的物品合并，价值第 $3$ 大的物品和价值第 $4$ 大的物品合并，以此类推，最后剩了一件的话就把它和一件价值为 $0$ 的物品合并就好了。


AT 特有的小码量，时间复杂度 $O(n\log W)$。

```c++
#include<bits/stdc++.h>
#define int long long 
using namespace std;
const int N=2e5+10;
int T,n,w,ans;
vector<int> v[65];
struct node{ int x,y; }a[N];
signed main(){
	cin>>T;
	while(T--){
		cin>>n>>w;
		for(int i=1;i<=n;i++) cin>>a[i].x>>a[i].y,v[a[i].x].push_back(a[i].y);
		for(int i=0;i<=60;i++){
			if(!v[i].size()) continue;
			sort(v[i].begin(),v[i].end());
			if(w&(1ll<<i)) ans+=v[i].back(),v[i].pop_back();
			if(!v[i].size()) continue;
			for(int j=v[i].size()-1;j>=1;j-=2) v[i+1].push_back(v[i][j]+v[i][j-1]);
			if(v[i].size()&1) v[i+1].push_back(v[i][0]);
		}
		cout<<ans<<"\n";
		for(int i=0;i<=60;i++) v[i].clear();
		ans=0; 
	}
	return 0;
}
```

---

### 题解 15：题解：[ARC201B] Binary Knapsack

- 作者：A2ure_Sky（UID 665592）
- 发布时间：2025-09-12 16:18
- 点赞：0
- 原文链接：https://www.luogu.com.cn/article/n7ffsosk

### [题目传送门](https://www.luogu.com.cn/problem/AT_arc201_b)

> 贪心

## 题意

有 $N$ 个物品，第 $i$ 个物品重量为 $2^{X_i}$，价值为 $Y_i$。

你可以从中选择任意多个重量之和不超过 $W$ 的物品，求它们价值之和的最大值。

$1\le N\le 2\times 10^5,1\le W\le 10^{18},0\le X_i<60,1\le Y_i\le 10^9$。

## 题解

我的贪心太弱了，写篇题解巩固一下。

数据范围很大，不能背包，会想到考虑贪心。

这题的关键信息就是所有物品的重量都是 $2^k$，我们考察这使得这个背包具备了什么性质。

首先物品种类最多只有 $60$ 种，且两个重量同为 $2^k$ 的物品可以合并为一个重量为 $2^{k+1}$ 的物品，其新物品的价值为两个物品的价值之和，选择这个新物品的意义就是同时选择这两个物品。

我们要制定一个合并的策略，唯一准则是要满足对于任何原问题的解，存在一个合并后问题的解使得总价值相同。

策略如下：
1. 从低到高位合并，假设当前合并到了第 $i$ 位。
2. 如果 $W$ 在当前位置是 $1$ 是必选的，因为这个操作不会影响更高位的选择。
3. 进行完 2. 操作后，当前这位一定变为了 $0$，由于后面的物品的重量都不小于当前物品重量的两倍，所以重量为 $2^i$ 和 $2^{i+1}$ 物品对后面的限制是一样的，所以此时我们不管选一个还是选两个当前位的物品，都会对更高位产生一样的限制，换句话说，拿一件时可以多拿一件，此时我们不妨直接贪心地将所有物品从大到小两两合并，传递到下一位去。
4. 如果当前位置有奇数个物品，合并的时候就会多出来一个，但是我们此时不妨直接将这个物品的重量看做 $2^{i+1}$ 传递到下一位去，因为对后面的限制是一样的。

到这里就讲的差不多了，上代码。

## 代码

```cpp
#include <bits/stdc++.h>
#define int long long 
using namespace std;

int n,w;
vector<int> a[60];
void solve(){
    int ans=0;
    cin>>n>>w;
    for(int i=1;i<=n;i++){
        int x,y;
        cin>>x>>y;
        a[x].emplace_back(y);
    }
    for(int i=0;i<60;i++){
        if(a[i].empty()) continue;
        sort(a[i].begin(),a[i].end());
        if(w&(1LL<<i)) ans+=a[i].back(),a[i].pop_back();
        if(a[i].empty()||i==59) continue;
        for(int j=a[i].size()-1;j>=1;j-=2) a[i+1].emplace_back(a[i][j]+a[i][j-1]);
        if(a[i].size()&1) a[i+1].emplace_back(a[i][0]);
    }
    for(int i=0;i<60;i++) a[i].clear();
    cout<<ans<<"\n";
}

signed main(){
    cin.tie(nullptr)->sync_with_stdio(false);
    int T; cin>>T;
    while(T--) solve();
    return 0;  
}

```

---

### 题解 16：题解：AT_arc201_b [ARC201B] Binary Knapsack

- 作者：xuanfeng101（UID 1390034）
- 发布时间：2025-06-28 11:53
- 点赞：0
- 原文链接：https://www.luogu.com.cn/article/wdm7h16a

## 题解
本题初看像一个**背包**，再看数据范围发现~~背包不了一点~~。那么这种情况下类似的技巧是 dp 不行那就考虑**贪心**。这里首先有个很妙的转化就是题目要求我们求体积**最多**为 $w$，而我们可以通过加入价值为 0 的物品使得它的限制增强为体积**是** $w$ 的最大价值。

然后我们可以观察一下这个很特别的体积表示，它是一个 2 的**幂次**，所以只有一种情况下体积为奇数且为 1。那如果 $w$ 为奇数的话，我们就必须选一个这样的物品。这好说啊，**优先队列**取个**权值最大值**即可。然后，$w$ 就变成了偶数了。那这个时候又是一个可以进行的决策就是，所有为 $1$ 的物品要选就必须选**偶数件**，那就可以两两配对，体积翻倍，权值相加。这里还有个显然小贪心就是每次选**当前最大**两个合并。现在，所有体积都是偶数了，这个时候怎么办？全部除以 2，这样所有为 $2$ 的物品就又变为 $1$ 了，且 $w$ 为奇数，重复贪心策略即可。

这里实现的时候可以用一个 $tag$ 表示全局除以了多少次 2。
## 时间复杂度
$O(n \log n + \log w)$
## Code

```cpp
#include <bits/stdc++.h>
#define int long long
using namespace std;
struct Node
{
    int v, w;
    bool operator< (const Node& W) const 
    {
        if (v == W.v) return w < W.w;
        return W.v < v;
    }
};

signed main()
{
    int T;
    cin >> T;
    while (T -- )
    {
        int n, w;
        int ans = 0, tag = 0;
        cin >> n >> w;
        priority_queue<Node> q;
        for (int i = 1; i <= n; i ++ )
        {
            int x, y;
            cin >> x >> y;
            q.push({x, y});
        }
        while (w)
        {
            q.push({tag, 0});
            if (w % 2 == 0) 
            {
                while (q.size() && q.top().v == tag)
                {
                    auto t1 = q.top();
                    q.pop();
                    if (q.size() && q.top().v == tag)
                    {
                        auto t2 = q.top();
                        q.pop();
                        q.push({tag + 1, t1.w + t2.w});
                    }
                }
                w /= 2, tag ++ ; 
            }
            else if (!(q.top().v - tag))
            {
                ans += q.top().w;
                q.pop();
                w -- ;
            }
        }
        cout << ans << endl;
    }
    return 0;
}
```

---

### 题解 17：题解：AT_arc201_b [ARC201B] Binary Knapsack

- 作者：greater_than（UID 709636）
- 发布时间：2025-06-23 21:51
- 点赞：0
- 原文链接：https://www.luogu.com.cn/article/e26b5x7u

也是赛时~~切~~ B 了，[Ac submission](https://atcoder.jp/contests/arc201/submissions/67005582)！

### 题意

给你 $N$ 物品，每个物品 $i$ 有两个属性，重量 $2^{x_i}$ 以及价值 $y_i$。

给你一个背包，空间为 $W$。问：在背包能装得下的情况下，最大价值为多少。

### 思路

可以看到物品的价值为 $2$ 的正整数次幂，所以考虑将 $W$ 也转化为二进制处理。

我们可以使用一个 `vector<int>t[66]`，$t_i$ 中的数的重量都小于 $2^{i}$。

考虑一个贪心：

1. 将 $W$ 化为二进制。
  
2. 我们亲自指定 $C_i$ 表示 $W$ 二进制上从右到左第 $i$ 位上的数：$0/1$。
  
  对于每一个 $W$ 的二进制位 $C_i$。若 $C_i$ 为 $1$，那么将 $t_i$ 中最大的数加入答案，并弹出。
  
3. 对于 $t_i$ 中剩下的数，我们从大到小两两合并到 $t_{i+1}$ 中，包括单个最小的数（如果长度为奇数的话）。
  
4. 最后输出答案。时间复杂度：$O(n\log n \log W)$。

---

