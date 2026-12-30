# AT_kupc2020_b Numbers on Papers

- 难度：提高+/省选−（difficulty=4）
- 标签：动态规划 DP
- 提供者：洛谷
- 时间限制：2000 ms
- 内存限制：1048576 KB
- 题目链接：https://www.luogu.com.cn/problem/AT_kupc2020_b

## 题目描述

有 $N$ 张编号从 $1$ 到 $N$ 的纸，每张纸上各写有 $K$ 个整数。

第 $i$ 张纸上写的整数为 $v_{i,1},\ v_{i,2},\ \ldots,\ v_{i,K}$。

现在要从每张纸上各自独立地选出一个整数，组成一个数列，使得第 $i$ 项为从第 $i$ 张纸上选出的整数。

这样的数列共有 $K^N$ 种可能，其中有多少种是广义单调递增的？由于答案可能非常大，请输出其对 $10^9+7$ 取模的结果。

这里，数列 $A=(a_1,\ a_2,\ \ldots,\ a_N)$ 被称为广义单调递增，是指对于所有 $i\ (1 \leq i \leq N-1)$，都有 $a_i \leq a_{i+1}$。

## 输入格式

输入按以下格式从标准输入读入。

> $N$ $K$ $v_{1,1}$ $v_{1,2}$ $\cdots$ $v_{1,K}$ $v_{2,1}$ $v_{2,2}$ $\cdots$ $v_{2,K}$ $\vdots$ $v_{N,1}$ $v_{N,2}$ $\cdots$ $v_{N,K}$

## 输出格式

请输出满足题意的广义单调递增数列的种数，对 $10^9+7$ 取模。

## 样例

### 样例输入 #1

```text
2 2
2 4
1 5
```

### 样例输出 #1

```text
2
```

### 样例输入 #2

```text
2 3
4 5 6
1 2 3
```

### 样例输出 #2

```text
0
```

### 样例输入 #3

```text
20 20
2 8 12 17 19 29 41 53 57 62 63 65 67 70 71 74 76 77 96 100
2 3 9 13 15 16 20 26 28 33 38 39 46 51 58 59 74 92 93 99
2 5 6 9 19 20 22 24 26 35 41 45 56 60 62 74 76 81 83 96
3 7 10 11 13 15 17 20 22 26 34 35 43 59 68 78 82 83 85 93
1 7 11 14 17 26 37 41 45 49 62 63 64 67 71 74 88 89 91 94
12 15 17 19 22 24 28 29 31 46 50 51 55 59 64 65 74 79 91 95
7 11 17 22 23 27 29 33 37 39 45 50 51 52 62 67 69 71 85 90
9 11 12 18 22 30 40 41 43 49 51 59 62 71 74 94 95 96 99 100
15 17 21 23 24 28 33 39 44 45 48 52 54 59 72 76 88 89 99 100
1 6 12 13 14 21 25 37 48 49 56 57 71 72 77 79 83 85 93 98
10 20 22 25 34 45 49 52 58 60 62 67 69 74 75 77 81 84 96 97
6 7 23 36 41 43 45 46 50 51 52 57 58 61 73 74 85 87 94 97
4 20 26 36 37 41 44 45 47 51 56 57 72 73 74 79 86 91 97 98
8 10 17 24 25 29 31 32 34 46 53 57 60 71 74 78 79 80 90 91
12 15 16 17 27 32 33 35 41 51 55 56 58 67 69 71 74 89 90 91
4 13 17 24 25 27 39 40 43 48 51 54 61 62 63 68 72 76 87 90
8 10 12 18 22 37 40 43 46 50 51 58 59 65 74 85 86 89 96 98
1 9 16 17 19 34 37 50 54 55 57 58 59 69 72 76 77 84 92 99
3 10 11 12 13 17 24 28 36 39 45 49 50 58 74 78 79 80 84 93
5 15 16 20 22 24 29 41 44 55 56 60 62 63 68 73 85 86 93 100
```

### 样例输出 #3

```text
188926982
```

## 提示

### 限制条件

- $1 \leq N \leq 100$
- $1 \leq K \leq 10000$
- $1 \leq v_{i,1} < v_{i,2} < \cdots < v_{i,K} \leq 10^9\ (1 \leq i \leq N)$
- 输入均为整数。

### 样例解释 1

所有可能的数列如下，共 $4$ 种：
- $(2,1)$
- $(2,5)$
- $(4,1)$
- $(4,5)$

其中广义单调递增的有 $(2,5)$ 和 $(4,5)$，所以答案是 $2$。

### 样例解释 2

也有可能无论如何选都无法组成广义单调递增的数列。

### 样例解释 3

请注意输出时要对 $10^9+7$ 取模。

由 ChatGPT 4.1 翻译

## 题解（共 4 篇，已抓取 4 篇）

### 题解 1：题解：AT_kupc2020_b Numbers on Papers

- 作者：Public_leda_team（UID 1122295）
- 发布时间：2024-10-16 13:25
- 点赞：1
- 原文链接：https://www.luogu.com.cn/article/g7i59tc4

很简单的 dp 题。

我们设 $dp_{i, j}$ 为选了第 $i$ 第 $j$ 列时的方案数，那么转移很显然：

$$
dp_{i, j} = \sum_{l = 1} ^ k[a_{i - 1,l} \le a_{i, j}]dp_{i - 1, l}
$$

这样做是 $O(nk^2)$ 的，考虑优化。我们发现一定存在一个分界点 $l'$ 满足 $\displaystyle\sum_{i = l'} ^ k[a_{i - 1, l} \le a_{i, j}] = k - l' + 1$，这个分界点显然可以二分查找或者双指针搞出来，在使用前缀和优化即可拿到满分，时间复杂度 $O(nk\log k)$ 或 $O(nk)$，这里给出 $O(nk\log k)$ 的解法，并且使用倒推：

```cpp
#include <bits/stdc++.h>
#define int long long
int n, k;
int a[106][10006];
int dp[106][10006];
int pre[10006];
constexpr int P = 1e9 + 7;
int find(int idx, int val) {
  int l = 1, r = k;
  int ans = -1;
  while (l <= r) {
    int mid = l + r >> 1;
    if (a[idx][mid] >= val) {
      r = (ans = mid) - 1;
    } else {
      l = mid + 1;
    }
  }
  return ans;
}
int32_t main() {
  std::cin >> n >> k;
  for (int i = 1; i <= n; ++i) {
    for (int j = 1; j <= k; ++j) {
      std::cin >> a[i][j];
    }
  }
  for (int i = 1; i <= k; ++i) dp[n][i] = 1;
  for (int i = n - 1; i; --i) {
    for (int j = 1; j <= k; ++j) pre[j] = (pre[j - 1] + dp[i + 1][j]) % P;
    for (int j = 1; j <= k; ++j) {
      int pos = find(i + 1, a[i][j]);
      if (pos == -1) continue;
      dp[i][j] = (dp[i][j] + pre[k] - pre[pos - 1]) % P;
    }
  }
  int ans = 0;
  for (int i = 1; i <= k; ++i) {
    ans = (ans + dp[1][i]) % P;
  }
  std::cout << ans << "\n";
}
```

---

### 题解 2：题解：AT_kupc2020_b Numbers on Papers

- 作者：junee（UID 757101）
- 发布时间：2024-10-16 16:35
- 点赞：0
- 原文链接：https://www.luogu.com.cn/article/b004iwtm

# AT_kupc2020_b 题解

## 前置知识

二分，树状数组。

## 题目分析

设 $f_{i,j}$ 表示到第 $i$ 张纸第 $j$ 个数的非降序列有几个，转移是好转移的，由于题目是单调递增的，我们可以直接二分查找可转移的，如果不单调的话，我们也可以离散后放树状数组上维护。

转移方程：

$$f_{i,j}=\sum_{a_{i-1,x}\le a_{i,j},x \in [1,k]} f_{i-1,j}$$

## Code

二分代码

```
#include<iostream>
#include<iomanip>
#include<cstring>
#include<algorithm>
#include<cmath>
#include<random>
#include<chrono>
#include<vector>
using namespace std;
mt19937_64 rnd(chrono::steady_clock::now().time_since_epoch().count());
typedef long long LL;
const int N=110,M=1e4+10,K=1e6+10,p=1e9+7;
int n,k,a[N][M];
LL f[N][M],s[N][M];
int find(int i,int x){
	int l=0,r=k;
	while(l<r){
		int mid=(l+r+1)>>1;
		if(a[i][mid]<=x)l=mid;
		else r=mid-1;
	}
	return l;
}
int main(){
	cin>>n>>k;
	for(int i=1;i<=n;i++)
		for(int j=1;j<=k;j++)
			cin>>a[i][j];
	for(int i=1;i<=k;i++)f[1][i]=1,s[1][i]=s[1][i-1]+1;
	for(int i=2;i<=n;i++){
		for(int j=1;j<=k;j++){
			f[i][j]=(f[i][j]+s[i-1][find(i-1,a[i][j])])%p;
			s[i][j]=(s[i][j-1]+f[i][j])%p;
		}
	}
	LL ans=0;
	for(int i=1;i<=k;i++){
		ans=(ans+f[n][i])%p;
	}
	cout<<ans;
	return 0;
}
```

树状数组代码

```
#include<iostream>
#include<iomanip>
#include<cstring>
#include<algorithm>
#include<cmath>
#include<random>
#include<chrono>
#include<vector>
using namespace std;
mt19937_64 rnd(chrono::steady_clock::now().time_since_epoch().count());
typedef long long LL;
const int N=110,M=1e4+10,K=1e6+10,p=1e9+7;
int n,k,a[N][M];
LL f[N][M];
vector<int>nums;
int find(int x){
	return lower_bound(nums.begin(),nums.end(),x)-nums.begin();
}
struct DS{
	int n;
	LL tr[K];
	void init(){
		for(int i=0;i<=n;i++)tr[i]=0;
	}
	void add(int x,LL c){
		for(;x<=n;x+=x&-x)tr[x]=(tr[x]+c)%p;
	}
	LL ask(int x){
		LL res=0;
		for(;x;x-=x&-x)res=(res+tr[x])%p;
		return res%p;
	}
}bit1,bit2;
int main(){
	cin>>n>>k;
	for(int i=1;i<=n;i++)
		for(int j=1;j<=k;j++){
			cin>>a[i][j];
			nums.push_back(a[i][j]);
		}
	sort(nums.begin(),nums.end());
	nums.erase(unique(nums.begin(),nums.end()),nums.end());
	bit1.n=bit2.n=nums.size()+1;
	for(int i=1;i<=n;i++)
		for(int j=1;j<=k;j++)
			a[i][j]=find(a[i][j])+1;
	bit1.init(),bit2.init();
	for(int i=1;i<=k;i++)f[1][i]=1,bit1.add(a[1][i],1);
	for(int i=2;i<=n;i++){
		for(int j=1;j<=k;j++){
			f[i][j]=bit1.ask(a[i][j]);
			bit2.add(a[i][j],f[i][j]);
		}
		swap(bit1,bit2);
		bit2.init();
	}
	LL ans=0;
	for(int i=1;i<=k;i++)ans=(ans+f[n][i])%p;
	cout<<ans<<'\n';
	return 0;
}
```

---

### 题解 3：题解：AT_kupc2020_b Numbers on Papers

- 作者：_sin_（UID 543427）
- 发布时间：2024-10-16 14:48
- 点赞：0
- 原文链接：https://www.luogu.com.cn/article/w58m1q98

考虑 DP ，记 $f_{i,j}$ 为 $b_i=j$ 的方案数。那么 $f_{i,j}=\sum_{a_{i-1,k} \le a_{i,k}} f_{i-1,k}$。这个方程是简单的，暴力做的话是 $O(nm^2)$ 的。

注意到每一行单调递增，所以转移的时候可以双指针优化，时间复杂度 $O(nm)$。

代码：

```cpp
#include<bits/stdc++.h>
#define ll long long
using namespace std;

int read(){
    int x=0,f=1;char ch=getchar();
    while(ch<'0'||'9'<ch){if(ch=='-')f=-1;ch=getchar();}
    while('0'<=ch&&ch<='9'){x=x*10+ch-'0';ch=getchar();}
    return f*x;
}

const int N = 105,M=10005,mod=1e9+7;
int n,m,a[5][M],i,j;
ll sf=0,ans=0,f[5][M];

int main(){
    n=read(),m=read();
    for(int t=1;t<=n;t++){
        for(int k=1;k<=m;k++)f[t&1][k]=0;
        for(int k=1;k<=m;k++)a[t&1][k]=read();
        if(t==1)
        for(int k=1;k<=m;k++)f[t&1][k]=1;
        else
        for(i=j=1,sf=0;j<=m;j++){
            while(a[(t-1)&1][i]<=a[t&1][j]&&i<=m){
                sf=(sf+f[(t-1)&1][i])%mod;
                i++;
            }
            f[t&1][j]=sf;
        }
    }
    for(int i=1;i<=m;i++)ans=(ans+f[n&1][i])%mod;
    printf("%lld\n",ans);return 0;
}
```

---

### 题解 4：题解：AT_kupc2020_b Numbers on Papers

- 作者：Yuneko（UID 820056）
- 发布时间：2024-10-16 13:31
- 点赞：0
- 原文链接：https://www.luogu.com.cn/article/tkr4ivzx

# 题目链接

[AT_kupc2020_b Numbers on Papers](https://www.luogu.com.cn/problem/AT_kupc2020_b)

# 解题思路

我们发现，要让选取的元素依次不降，显然我们可以使用 dp 来解决。

容易得出状态 $dp_{i,j}$ 表示考虑到前 $i$ 行当前选取的末尾的数字为 $j$ 时的方案数。

转移为 $dp_{i,j} = \sum_{k=1}^{j} dp_{i-1,k}$。

注意此时要注意先做好边界的状态。

容易发现，此时可以使用树状数组维护值域，注意需要离散化。

时间复杂度为 $O(nm \log V)$，其中 $V$ 为值域。

考虑优化。

我们发现可以将状态重新设置为 $dp_{i,j}$ 表示考虑到前 $i$ 行当前选取的末尾的数字为 $a_{i,j}$ 时的方案数。

那么此时不用离散化，直接使用双指针维护即可。

时间复杂度 $O(nm)$。

# 参考代码

```cpp
#include<bits/stdc++.h>
using namespace std;
//#define map unordered_map
#define re register
#define ll int
#define forl(i,a,b) for(re ll (i)=(a);i<=(b);(i)++)
#define forr(i,a,b) for(re ll (i)=(a);i>=(b);(i)--)
#define forll(i,a,b,c) for(re ll (i)=(a);i<=(b);(i)+=(c))
#define forrr(i,a,b,c) for(re ll (i)=(a);i>=(b);(i)-=(c))
#define pii pair<ll,ll>
#define mid ((l+r)>>1)
#define lowbit(x) (x&-x)
#define pb push_back
#define IOS ios::sync_with_stdio(0),cin.tie(0),cout.tie(0);
#define endl '\n'
#define QwQ return 0;
#define db long double
#define ull unsigned long long
#define lcm(x,y) (1ll*(x)/__gcd(x,y)*(y))
#define Sum(x,y) (1ll*((x)+(y))*((y)-(x)+1)/2)
#define x first
#define y second
#define aty cout<<"Yes\n";
#define atn cout<<"No\n";
#define cfy cout<<"YES\n";
#define cfn cout<<"NO\n";
#define xxy cout<<"yes\n";
#define xxn cout<<"no\n";
#define printcf(x) x?cout<<"YES\n":cout<<"NO\n";
#define printat(x) x?cout<<"Yes\n":cout<<"No\n";
#define printxx(x) x?cout<<"yes\n":cout<<"no\n";
#define maxqueue priority_queue<ll>
#define minqueue priority_queue<ll,vector<ll>,greater<ll>>
#define bug cout<<"---------------------------------------\n";
template<typename T1,typename T2>bool Max(T1&x,T2 y){if(y>x)return x=y,1;return 0;}
template<typename T1,typename T2>bool Min(T1&x,T2 y){if(y<x)return x=y,1;return 0;}
ll _t_;
void _clear(){}
ll n,m,k;
ll a[110][10010];
ll tree[1000010];
ll mod=1e9+7;
map<ll,ll>mp,mp2;
void add(ll x,ll y){
    for(;x<=1e6+5;x+=lowbit(x))
        tree[x]=(tree[x]+y)%mod;
}
ll query(ll x)
{
    ll sum=0;
    for(;x;x-=lowbit(x))
        sum=(sum+tree[x])%mod;
    return sum;
}
ll dp[110][10010];
ll L,sum;
ll ans;
void solve()
{   
    _clear();
    cin>>n>>m;
    forl(i,1,n)
        forl(j,1,m)
            cin>>a[i][j];/*,mp[a[i][j]]=1;
    for(auto i:mp)
        mp2[i.x]=++k;
    forl(i,1,n)
        forl(j,1,m)
            a[i][j]=mp2[a[i][j]];*/
    forl(i,1,m)
        dp[1][i]=1;
       // add(a[1][i],1);
    forl(i,2,n)
    {
        L=0,sum=0;
        forl(j,1,m)
        {
            while(L<m && a[i-1][L+1]<=a[i][j])
                sum=(sum+dp[i-1][++L])%mod;
            dp[i][j]=(dp[i][j]+sum)%mod;
        }
      /*  forl(j,1,m)
            dp[i&1][a[i-2][j]]=0;
        L=0,sum=0;
        forl(j,1,m)
        {
            while(L<m && a[i-1][L+1]<=a[i][j])
                L++,
                sum=(sum+dp[(i+1)&1][a[i-1][L]])%mod;
            dp[i&1][a[i][j]]=(dp[i&1][a[i][j]]+sum)%mod;
        }*/
//        forl(j,1,m)
//            dp[i&1][a[i][j]]=(dp[i&1][a[i][j]]+query(a[i][j]))%mod;
//        forl(j,1,m)
//            add(a[i-1][j],-dp[(i+1)&1][a[i-1][j]]);
//        forl(j,1,m)
//            add(a[i][j],dp[i&1][a[i][j]]);        
    }
    forl(i,0,10005)
        ans=(ans+dp[n][i])%mod;
    cout<<ans<<endl;
}
int main()
{
//    freopen("tst.txt","r",stdin);
//    freopen("sans.txt","w",stdout);
    IOS;
    _t_=1;
  //  cin>>_t_;
    while(_t_--)
        solve();
    QwQ;
}
```

---

