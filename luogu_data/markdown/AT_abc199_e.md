# AT_abc199_e [ABC199E] Permutation

- 难度：提高+/省选−（difficulty=4）
- 标签：状压 DP
- 提供者：洛谷
- 时间限制：2000 ms
- 内存限制：1048576 KB
- 题目链接：https://www.luogu.com.cn/problem/AT_abc199_e

## 题目描述

请输出将 $ (1,\ 2,\ 3,\ \dots,\ N) $ 重新排列后得到的数列 $ a $，满足以下条件的方案数。

- 对于所有满足 $ 1 \le i \le M $ 的整数 $ i $，在 $ a_1,\ a_2,\ a_3,\ \dots,\ a_{X_i} $ 中，不超过 $ Y_i $ 的数最多只能有 $ Z_i $ 个。

## 输入格式

输入按以下格式从标准输入读入。

> $ N $ $ M $
> 
> $ X_1 $ $ Y_1 $ $ Z_1 $
> 
> $ X_2 $ $ Y_2 $ $ Z_2 $
> 
> $ X_3 $ $ Y_3 $ $ Z_3 $
> 
> $\vdots $
> 
> $ X_M $ $ Y_M $ $ Z_M $

## 输出格式

请输出答案。

## 样例

### 样例输入 #1

```text
3 1
2 2 1
```

### 样例输出 #1

```text
4
```

### 样例输入 #2

```text
5 2
3 3 2
4 4 3
```

### 样例输出 #2

```text
90
```

### 样例输入 #3

```text
18 0
```

### 样例输出 #3

```text
6402373705728000
```

## 提示

### 限制条件

- $ 2 \le N \le 18 $
- $ 0 \le M \le 100 $
- $ 1 \le X_i < N $
- $ 1 \le Y_i < N $
- $ 0 \le Z_i < N $
- 输入中的所有值均为整数。

### 样例解释 1

满足条件的 $ a $ 有以下 $ 4 $ 种：

- $ (1,\ 3,\ 2) $
- $ (2,\ 3,\ 1) $
- $ (3,\ 1,\ 2) $
- $ (3,\ 2,\ 1) $

$ (1,\ 2,\ 3) $ 和 $ (2,\ 1,\ 3) $ 不满足条件，因为在 $ a_1,\ a_2 $ 中，不超过 $ 2 $ 的数有 $ 2 $ 个，不符合要求。

由 ChatGPT 4.1 翻译

## 题解（共 9 篇，已抓取 9 篇）

### 题解 1：AT_abc199_e [ABC199E] Permutation 题解

- 作者：_BACKFIRE_（UID 804757）
- 发布时间：2023-06-07 17:09
- 点赞：5
- 原文链接：https://www.luogu.com.cn/article/568qzi6m

## 前言

为了纪念长沙市一中第二次思维训练。

[传送门](https://www.luogu.com.cn/problem/AT_abc199_e)

[blog](https://www.luogu.com.cn/blog/JJL0610666/solution-at-abc199-e)


### 题目翻译

给出一个数 $N$，和一个制约条件个数 $M$，接下来给出 $M$ 个制约条件 $X_i,Y_i,Z_i$，要求为在 $N$ 中选 $N$ 个数，要满足选的前 $X_i$ 个数中，小于 $Y_i$，的数不高于 $Z_i$ 个，求总共有多少种方案。

思路——状压 dp。

一看数据范围 $N \le 18$ 就可以想到**状压 dp**。

以 $i$ 为状态，状态转移方程如下。

$$\left\{\begin{matrix}
f_0=0
\\f_i=\sum[i \mathop{\mathrm{and}} (1 \mathop{\mathrm{lsh}} (j - 1))]{f_j} 
\end{matrix}\right.
$$

### 判断

如何判断 $i$ 无法满足条件呢？

我们使用 $\operatorname{sum}$ 记录一个数在 **二进制** 下的 $1$ 的个数。

如果 $sum(i\mathop{\mathrm{and}} (1 \mathop{\mathrm{lsh}} y_j)-1)\ge z_j$ 就跳过。

# AC Code

```cpp
#include <bits/stdc++.h>
#define int long long
using namespace std;

int n,m,x[101],y[101],z[101];
int f[1 << 19];

int sum(int x){
	int sums=0;
	while(x){
		++sums;
		x &= (x - 1); 
	}
	return sums;
}

signed main(){
	scanf("%d%d", &n, &m);
	for(int i = 1;i <= m;i++){
		scanf("%d%d%d", x+i, y+i, z+i);
	}
	f[0] = 1;
	for(int i = 0;i < (1 << n);i++){
		bool can=0;
		for(int j = 1;j <= m;j++){
			if(sum(i) <= x[j] && sum(i & ((1 << y[j]) - 1)) > z[j]){
				can = 1;
				break; 
			}
		}
		if(can)
			continue;
		for(int j = 1;j <= n;j++){
			if(i & (1 << (j - 1))){
				f[i] += f[i ^ (1 << (j - 1))];
			}
		}
	}
	cout<<f[(1 << n) - 1];
	return 0;
}
```

---

### 题解 2：题解：AT_abc199_e [ABC199E] Permutation

- 作者：_TwilightSnow_（UID 846041）
- 发布时间：2026-01-31 16:48
- 点赞：3
- 原文链接：https://www.luogu.com.cn/article/9wm3l86x

看到 $N \le 18$，很容易可以想到状压 DP。设 $f_i$ 表示状态为 $i$ 时的方案数，其中，二进制下的 $i$ 中的第 $j$ 位表示 $j$ 是否被选。想想没有限制的时候怎么做，设最后选的是数 $j$，转移方程式就是 $f_i=f_i+f_{i-2^{j-1}}$，就是从还没选 $j$ 的状态转移过来（选了 $j$）。加上限制以后，我们只需要标记每一个是否合法，在计算的时候跳过即可，具体如何判断会在我的代码注释中解释。

注意要开 long long。

:::success[AC Code]
```
#include<bits/stdc++.h>
using namespace std;
#define int long long
#define rep(i, l, r) for (int i = (l); i <= (r); i++)
#define cal(x) __builtin_popcountll(x)
const int M = 102, S = 1 << 18;
int n, m, x[M], y[M], z[M], st[S], f[S];
signed main() {
	ios::sync_with_stdio(0);
	cin.tie(0), cout.tie(0);
	cin >> n >> m, f[0] = 1;
	rep(i, 1, m) cin >> x[i] >> y[i] >> z[i];
	rep(i, 0, (1 << n) - 1) rep(j, 1, m)
		if (cal(i) <= x[j] && cal(i & ((1 << y[j]) - 1)) > z[j])
			{ st[i] = 1; break; }
	// 在选前x_j个数时，如果这些数中小于等于y_j的数量大于z_j既不合法 
	// cal是一个计算二进制下x中1的个数的函数，i & ((1 << y[j]) - 1)就是所有<=y_j的数的状态 
	// 为啥当选了大于x_j个数的时候就不用判断了呢？因为它不合法的转移状态已经被忽略了，
	// 相当于将不合法的状态删去了。判断为不合法就可以直接 break 了。 
	rep(i, 0, (1 << n) - 1) if (!st[i])	rep(j, 1, n) 
		if (i & (1 << j - 1)) f[i] += f[i - (1 << j - 1)];
	return cout << f[(1 << n) - 1], 0;
}
```
:::

---

### 题解 3：题解：AT_abc199_e [ABC199E] Permutation

- 作者：wyyinput（UID 1077933）
- 发布时间：2025-07-10 18:59
- 点赞：3
- 原文链接：https://www.luogu.com.cn/article/ifsl6stt

看到 $1 \le N \le 18$，不难想到状压 DP。

设 $f[i][j]$ 为枚举到第 $i$ 位，状态为 $j$ 的方案数。如果 $2^{j-1}=1$，则前 $i$ 位有 $j$ 这个数。初值 $f[0][0]=1$，相当于不处理有一种方案。答案就是 $f[N][2^N-1]$，相当于考虑完了 $N$ 个数且每个数必须选。

状态转移也不难想，设 $k$ 为前 $i-1$ 位的所有合法方案，则 $f[i][j]=f[i-1][k]$。

接下来说一下判断状态是否合法。定义 $a[x][y]=z$ 表示前 $x$ 位小于等于 $y$ 的数最多有 $z$ 个，所以初值为无穷大。对于输入的 $x_i,y_i,z_i$ 直接存进 $a$ 数组。判断就直接用 $a$ 数组。详见注释。
```cpp
#include<bits/stdc++.h>
#define int long long
using namespace std;
int n,m,x[101],y[101],z[101],a[19][19];
int f[19][262144];
bool check(int now,int k){
	int cnt=0;//小于等于i的个数
	for(int i=1;i<=n;i++){//枚举小于i的数
		if(k&(1<<(i-1))){//k被选了
			cnt++;//小于等于i的个数增加一
		}
		if(cnt>a[now][i]){//大于限制
			return false; 
		}
	}
	return true;
}
signed main(){
	scanf("%lld%lld",&n,&m);
	for(int i=1;i<=n;i++){
		for(int j=1;j<=n;j++){
			a[i][j]=INT_MAX;
		}
	}
	for(int i=1;i<=m;i++){
		scanf("%lld%lld%lld",x+i,y+i,z+i);
		a[x[i]][y[i]]=min(a[x[i]][y[i]],z[i]);
	}
	f[0][0]=1;
	for(int i=1;i<=n;i++){//枚举位置
		for(int j=0;j<(1<<n);j++){//枚举情况
			if(check(i,j)){
				for(int l=1;l<=n;l++){
					if(!((1<<(l-1))&j)){
						continue;
					}
					f[i][j]+=f[i-1][j^(1<<(l-1))];
				}
			}
		}
	}
	printf("%lld\n",f[n][(1<<n)-1]);
	return 0;
}
```

[AC 记录](https://atcoder.jp/contests/abc199/submissions/67469343)

---

### 题解 4：ABC199E

- 作者：_ChiFAN_（UID 520748）
- 发布时间：2023-06-03 13:23
- 点赞：4
- 原文链接：https://www.luogu.com.cn/article/2touba8h

考虑状压。

设计状态 $dp_{i,j}$ 表示考虑 $i$ 个数，每个数的使用情况的二进制压缩表示为 $j$ 的情况下的方案数。

然后去正常转移。

唯一特殊的是将限制放在点上，假若这个点转移时不满足限制直接让其的方案数为 $0$。

```cpp
#include<bits/stdc++.h>
#define int long long
using namespace std;
const int maxn = 20;
const int maxv = 1e6+114;
int dp[maxn][maxv];
int n,m;
vector< pair<int,int> >imp[maxn];
void check(int i,int j){//假若状态不合法直接 pass
	for(pair<int,int> now:imp[i+1]){
		int cnt=0;
		for(int pos=0;pos<n;pos++){
			if(j&(1<<pos)){
				if((pos+1)<=now.first) cnt++;
			}
		}
		if(cnt>now.second){
			dp[i][j]=0;	
		} 
	}
} 
signed main(){
	cin>>n>>m;
	for(int i=1;i<=m;i++){
		int x,y,z;
		cin>>x>>y>>z;
		imp[x].push_back(make_pair(y,z));
	}	
	for(int i=0;i<n;i++) dp[0][1<<i]=1,check(0,1<<i);
	for(int i=1;i<n;i++){
		for(int j=0;j<(1<<n);j++){
			for(int k=0;k<n;k++){
				if(j&(1<<k)){
					dp[i][j]+=dp[i-1][j^(1<<k)];
				}
			} 
			check(i,j);
		}
	}
	cout<<dp[n-1][(1<<n)-1];
}
```

---

### 题解 5：ABC199E题解

- 作者：黑部奈叶香（UID 714821）
- 发布时间：2022-12-28 20:51
- 点赞：2
- 原文链接：https://www.luogu.com.cn/article/6q420xn4

首先考虑没有限制的情况怎么做。

因为有 $ N \leq 18 $，不难想到状压。

设 $ dp_0=1,dp_{i}=\sum{dp_j}(j \subseteq i,\left| i \setminus j \right|=1) $，代表初始状态，表示没有限制的情况。

然后在转移的时候，每次枚举下一位要填的数，检查是否满足限制条件，如果满足条件类似上面的方程转移即可，否则不合法，不累计答案。

这样总时间复杂度 $ \mathcal{O}(2^n \times n) $，可以通过。

代码：

```cpp
#include <bits/stdc++.h>
using namespace std;
#define int long long
int n,m;
int x[105],y[105],z[105];
bitset<2000020>vis;
int f[1<<20];
signed main()
{
	cin>>n>>m;
	for(int i=1;i<=m;i++)
	cin>>x[i]>>y[i]>>z[i];
	for(int i=1;i<1<<n;i++)
		for(int j=1;j<=m;j++)
			if(__builtin_popcountll(i)<=x[j] and __builtin_popcountll(i&((1<<y[j])-1))>z[j])
				vis[i]=1;
	f[0]=1;
	for(int i=1;i<1<<n;i++)
	{
		if(vis[i])
		continue;
		for(int j=1;j<=n;j++)
			if(i&(1<<j-1))
				f[i]+=f[i-(1<<j-1)];
	}
	cout<<f[(1<<n)-1];
}
```

---

### 题解 6：题解：AT_abc199_e [ABC199E] Permutation

- 作者：banglee（UID 681292）
- 发布时间：2026-03-20 13:28
- 点赞：1
- 原文链接：https://www.luogu.com.cn/article/9radxrr8

[题目传送门](https://www.luogu.com.cn/problem/AT_abc199_e)

## 思路
注意到 $N \le 18$，考虑状压。

设 $dp_{msk}$ 表示当前已经选了 $msk$ 这个集合里的数，填到了排列的前 $\text{popcount}(msk)$ 个位置，且满足所有条件的方案数。

那么状态转移就是枚举下一个位置放哪个还没用过的数。

关键在于什么时候检查条件。题目说“前 $X_i$ 个位置中，$\le Y_i$ 的数至多 $Z_i$ 个”，所以只有当 $\text{popcount}(msk) = X_i$ 的时候才需要检查第 $i$ 条条件。

检查方法就是数一下 $msk$ 里编号 $\le Y_i$ 的位有几个，超过 $Z_i$ 就说明当前状态不合法，直接跳过不往后转移。

时间复杂度为 $O(2^N \cdot (N+M))$。

## Code
```cpp line-numbers
#include<bits/stdc++.h>
using namespace std;
#define int long long
int n,m,x[105],y[105],z[105],dp[1<<18];
signed main() {
	ios::sync_with_stdio(false),cin.tie(0),cout.tie(0);
	cin>>n>>m;
	for (int i=0;i<m;i++)
		cin>>x[i]>>y[i]>>z[i];
	dp[0]=1;
	for (int msk=0;msk<(1<<n);msk++) {
		if (dp[msk]==0) continue;
		int p=__builtin_popcount(msk);
		bool flag=true;
		for (int i=0;i<m;i++)
			if (x[i]==p) {
				int cnt=0;
				for (int j=0;j<y[i];j++)
					if (msk&(1<<j)) cnt++;
				if (cnt>z[i]) {
					flag=false;
					break;
				}
			}
		if (!flag) continue;
		for (int j=0;j<n;j++)
			if (!(msk&(1<<j))) dp[msk|(1<<j)]+=dp[msk];
	}
	cout<<dp[(1<<n)-1];
	return 0;
}
```

---

### 题解 7：题解：AT_abc199_e [ABC199E] Permutation

- 作者：lrbkdgw（UID 1137587）
- 发布时间：2026-02-01 15:56
- 点赞：1
- 原文链接：https://www.luogu.com.cn/article/1uzyhirp

设 $dp_s$ 为已经在数列 $a$ 中的数的集合为 $s$ 时的方案数，那么，若 $s$ 满足条件，那么 $dp_s=\sum_{j \in s} dp_{s-j}$。否则，$dp_s=0$。 

接下来，就是考虑如何判断 $s$ 是否满足条件。对于 $dp_s$，设 $s$ 中元素个数为 $k$，第 $i$ 个条件可以分类

- 如果 $k>X_i$，那么
  - 若 $s$ 满足这条条件，那么 $s$ 的所有 $\geq k$ 的子集也必定满足这条条件，可以正常转移。
  - 若 $s$ 不满足条件，那么 $s$ 的所有 $\geq k$ 的子集也必定不满足条件，正常转移不影响结果。
  - 因此，无视这条条件不会对 $dp_s$ 产生影响。
- 否则，就直接判断 $a$ 中 $\leq Y_i$ 的元素个数是否 $\leq Z_i$ 即可。

:::success[Code]

[提交记录](https://atcoder.jp/contests/abc199/submissions/72929480)

```cpp
#include<bits/stdc++.h>
#define ll long long
using namespace std;
const ll N=19;
struct rule
{
    ll p1,p2,p3;
    bool operator <(const rule &y) const
    {
        return p2<y.p2;
    }
}r[105];
ll n,m;
ll dp[1<<N];
int main()
{
    ios::sync_with_stdio(0);
    cin.tie(0),cout.tie(0);
    cin>>n>>m;
    ll s=(1<<n);
    for(ll i=1;i<=m;i++)
    {
        cin>>r[i].p1>>r[i].p2>>r[i].p3;
    }
    sort(r+1,r+1+m);
    dp[0]=1;
    for(ll j=1;j<s;j++)
    {
        ll cnt=0,oododo=-1;
        vector<ll> rep;
        for(ll i=1;i<=n;i++)
        {
            if(j&(1<<(i-1)))cnt++,rep.push_back(i);
        }
        bool is_t=true;
        for(ll i=1;i<=m;i++)
        {
            if(cnt>r[i].p1)continue;
            while(rep[oododo+1]<=r[i].p2&&oododo<cnt-1)oododo++;
            if(oododo+1>r[i].p3)is_t=false;
        }
        if(!is_t){continue;}
        for(ll i=0;i<cnt;i++)
        {
            ll popo=rep[i];
            dp[j]+=dp[j-(1<<(popo-1))];
        }
    }
    cout<<dp[s-1];

    return 0;
}
```

:::

---

### 题解 8：题解：AT_abc199_e [ABC199E] Permutation

- 作者：Soh_paramEEMS（UID 870011）
- 发布时间：2025-02-18 21:34
- 点赞：0
- 原文链接：https://www.luogu.com.cn/article/8a0hx3lb

## 题意
有 $n$ 个学生，学号 $1$ 至 $n$。你现在需要把这 $n$ 个学生从左往右排成一行形成队伍，要满足如下所有 $m$ 个条件：

第 $i$ 个条件的格式是 $x,y,z$，表示队伍的前 $x$ 学生当中，学号小于等于 $y$ 的学生不能超过 $z$ 人。

求满足上面所有 $m$ 个条件的队伍有多少种不同的方案。

$2\le n\le 18,\ 1\le m\le 100$

## 思路
看到 $n$ 很小，想到状压 dp。

定义队伍状态 $s$，每一位表示第 $i$ 位学号是否有人。

一个队伍满足所有条件怎么判断，其实时间复杂度已经不成问题。

定义条件数组 $a_{x,y}$ 表示前 $x$ 人，学号小于等于 $y$ 的，最多有多少人，那么每个条件的输入，都有：$$a_{x,y}=\min{z}$$。

一个队伍状态 $s$ 中学生个数就是 $popcnt(s)$ ，表示 $s$ 二进制 $1$ 的个数。

那么只需要 $\Theta(n)$ 扫过去，枚举 $n$ 个学号，$i\in [1,n]$ 看看是否恒有学生个数 $tot\le a_{stu,i}$ 即可。

如果恒有说明是一个可行的状态。

将子集状态并起来相加，就可以算出总贡献了！

```cpp
#include<bits/stdc++.h>
using namespace std;
#define ll long long
const ll N=21,inf=0x7f7f7f7f;
ll n,m,a[N][N];//a(x,y):前x人学号在[1,y]最多人数 
ll f[1<<N];
ll popcnt(ll x)
{
	ll ret=0;
	while(x)
	{
		if(x&1)ret++;
		x>>=1;
	}
	return ret;
}
int main()
{
	scanf("%lld%lld",&n,&m);
	memset(a,inf,sizeof(a));
	for(int i=1;i<=m;i++)
	{
		ll x,y,z;
		scanf("%lld%lld%lld",&x,&y,&z);
		a[x][y]=min(a[x][y],z);
	}
	f[0]=1;
	for(int s=0;s<(1<<N);s++)
	{
		ll stu=popcnt(s),tot=0;
		bool flag=1;
		for(int i=1;i<=n;i++)//学号 
		{
			if(s&(1<<(i-1)))tot++;
			if(tot>a[stu][i]){flag=0;break;}
		}
		if(!flag)continue;//非法 
		for(int i=1;i<=n;i++)
		{
			ll sj=(1<<(i-1));
			if(s&sj)f[s]+=f[s^sj];
		}
	}
	printf("%lld",f[(1<<n)-1]);
	return 0;
}
```

---

### 题解 9：[ABC199E] Permutation

- 作者：Zirnc（UID 93259）
- 发布时间：2023-03-17 10:21
- 点赞：0
- 原文链接：https://www.luogu.com.cn/article/eyyq7kux

[BLOG](https://blog.chungzh.cn)

[ ABC199E Permutation](https://www.luogu.com.cn/problem/AT_abc199_e)

观察到 $N \le 18$，考虑状压 DP。$O(2^n \times n)$。

设 $f(S)$ 表示 $S$ 的方案数，其中 $S$ 二进制数的某一位为 $1$ 则表示选了这个数，为 $0$ 则表示还没选。转移时枚举每一位，如果为 $1$，就可以加上仅将这位改为 $0$ 的方案数。

在这一过程中，可以通过 `__builtin_popcount` 求出当前状态的 $1$ 的个数，就可以知道已经选了几个数。然后用 `check` 检验一下是否符合规则即可。

记得 $f(0)=1$，开 long long。

记忆化搜索（65ms）：

```cpp
#include <bits/stdc++.h>
using namespace std;
int n, m;
bool vis[1<<18];
long long f[1<<18];
struct rule {
	int y, z;
};
vector<rule> v[20];
bool check(int S) {
	int pct = __builtin_popcount(S);
	for (int i = 0; i < v[pct].size(); i++) {
		int cnt = 0;
		for (int j = 1; j <= n; j++)
			if (S&(1<<(j-1)))
				if (j <= v[pct][i].y) cnt++;
		if (cnt > v[pct][i].z) return false;
	}
	return true;
}
long long dfs(int S) {
	if (vis[S]) return f[S];
	vis[S] = 1;
	if (!check(S)) return f[S] = 0;
	
	for (int i = 1; i <= n; i++)
		if (S&(1<<(i-1)))
			f[S] += dfs(S^(1<<(i-1)));
			
	return f[S];
}
int main()
{
	
	cin >> n >> m;
	for (int i = 0; i < m; i++) {
		int x, y, z;
		cin >> x >> y >> z;
		v[x].push_back({y, z});
	}
	
	f[0] = 1;
	vis[0] = 1;
	cout << dfs((1<<n)-1) << endl;
	return 0;
}
```

递推写法（93ms）：

```cpp
	f[0] = 1;
	for (int i = 1; i < (1<<n); i++) {
		if (!check(i)) continue;
		for (int j = 1; j <= n; j++)
			if (i&(1<<(j-1)))
				f[i] += f[i^(1<<(j-1))];
	}
	cout << f[(1<<n)-1] << endl;
```

---

