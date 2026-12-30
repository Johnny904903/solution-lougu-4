# AT_abc427_f [ABC427F] Not Adjacent

- 难度：提高+/省选−（difficulty=4）
- 标签：折半搜索 meet in the middle
- 提供者：洛谷
- 时间限制：4000 ms
- 内存限制：1048576 KB
- 题目链接：https://www.luogu.com.cn/problem/AT_abc427_f

## 题目描述

给定一个长度为 $N$ 的整数序列 $A=(A_1,A_2,\ldots,A_N)$。

$A$ 有 $2^N$ 个子序列（不一定是连续的）。请你求出满足以下两个条件的子序列 $(A_{i_1},A_{i_2},\ldots,A_{i_k})\ (1\le i_1<i_2<\cdots<i_k\le N)$ 的个数：

- 在 $A$ 中选出的元素不能是相邻的。即对于所有 $1\le j<k$，都有 $1+i_j\ne i_{j+1}$。
- 所选元素的和是 $M$ 的倍数。即 $\displaystyle\sum_{j=1}^k A_{i_j}\equiv0\pmod{M}$。

即便两个子序列作为整数序列相同，只要它们选取元素的位置不同，也要分别计数。

## 输入格式

输入从标准输入读入，格式如下：

> $N$ $M$ $A_1$ $A_2$ $\ldots$ $A_N$

## 输出格式

输出满足条件的子序列个数。

## 样例

### 样例输入 #1

```text
7 6
3 1 4 1 5 3 2
```

### 样例输出 #1

```text
6
```

### 样例输入 #2

```text
15 10
5 5 5 5 5 5 5 5 5 5 5 5 5 5 5
```

### 样例输出 #2

```text
798
```

### 样例输入 #3

```text
20 998244353
778718481 719092922 676292280 713825156 0 434453766 620370916 67922064 0 577696866 21516423 955580612 955580612 0 332156721 0 0 0 632133714 500614291
```

### 样例输出 #3

```text
40
```

## 提示

### 样例解释 1

符合条件的子序列有以下六个：

- $()=()$
- $(A_1,A_3,A_5)=(3,4,5)$
- $(A_1,A_4,A_7)=(3,1,2)$
- $(A_1,A_6)=(3,3)$
- $(A_2,A_5)=(1,5)$
- $(A_3,A_7)=(4,2)$

因此，输出 `6`。

### 数据范围

- $1\le N\le60$
- $1\le M\le10^9$
- $0\le A_i<M$
- 所有输入均为整数。

由 ChatGPT 5 翻译

## 题解（共 20 篇，已抓取 20 篇）

### 题解 1：AT_abc427_f 题解

- 作者：Moya_Rao（UID 814130）
- 发布时间：2025-10-12 11:37
- 点赞：7
- 原文链接：https://www.luogu.com.cn/article/mj70dvys

不要脑子的双搜。只可惜赛时没怎么想这题。

$n \le 60$，这种数据范围，再结合上题目要求的这种总和余数性质，显而易见的，双搜。

但是看起来会炸啊！$n \div 2$ 是 $30$，$O(2^{30})$，很悬啊。

其实并不会，因为题目要求隔一个选一个，因此其实是只有 $30 \div 2 = 15$ 的，大概是 $O(2^{15})$ 的一个数量级。稳过！

那么就很显然了吧，从 $n \div 2$ 的这个位置切开，先处理前面，再处理后面。

但是有一个问题，由于我们是从 $n \div 2$ 切开的，因此 $n \div 2$ 前面和后面基本都是处理好了的，但是中间这个衔接的位置可能会出现挨着的情况。怎么办呢？没关系，在做第一次 DFS 的时候按照 $0/1$ 分别记录 $n \div 2$ 选与不选的情况，而后跑两回第二种 DFS，分别表示 $n \div 2 + 1$ 选与不选的情况，根据之前存储的对应选择 $0/1$ 来累加答案即可。

实现的具体细节见代码吧，代码不长且有注释。

```cpp
#include<bits/stdc++.h>
#define LL long long
#define UInt unsigned int
#define ULL unsigned long long
#define LD long double
#define pii pair<int,int>
#define pLL pair<LL,LL>
#define fr first
#define se second
#define pb push_back
using namespace std;
int n,m,a[65];LL Ans;
unordered_map<int,LL> mp[2];//记录
int read(){
    int su=0,pp=1;char ch=getchar();
    while(ch<'0'||ch>'9'){if(ch=='-')pp=-1;ch=getchar();}
    while(ch>='0'&&ch<='9'){su=su*10+ch-'0';ch=getchar();}
    return su*pp;
}//快读
void DFS_one(int u,int sum,int Ed,int opt){
    //u 表示当前到了哪个位置，sum 表示当前总和
    //Ed 表示最终要走到哪里，opt 表示上一位是否选择
    if(u==Ed){mp[opt][sum]++;return;}//到点记录
    DFS_one(u+1,sum,Ed,0);//不选这个值
    if(!opt)DFS_one(u+1,(sum+a[u])%m,Ed,1);
    //如果上一个值没选，那么这个值可以选
    return;//处理完毕，返回
}
void DFS_two(int u,int sum,int Ed,int vis,int opt){
    if(u==Ed){//走到终点了
        Ans+=mp[0][(m-sum)%m];//不选肯定 OK
        if(!vis)Ans+=mp[1][(m-sum)%m];//如果前面那位没选，那么这里可以选
        return;//到点了，不用再走了，返回
    }DFS_two(u+1,sum,Ed,vis,0);//不选这个值
    if(!opt)DFS_two(u+1,(sum+a[u])%m,Ed,vis,1);
    //如果上一个值没选，那么这个值可以选
    return;//处理完毕，返回
}
int main(){
    n=read(),m=read();//读入
    for(int i=1;i<=n;i++)a[i]=read();//读入
    if(n==1){cout<<(!a[1])+1<<"\n";return 0;}//特判 n=1 的情况
    DFS_one(1,0,n/2+1,0);//首先进行第一次搜索，记录前半段数值
    DFS_two(n/2+2,0,n+1,0,0);//紧挨着左边那位不选的情况
	DFS_two(n/2+2,a[n/2+1],n+1,1,1);//紧挨着左边那位选的情况
	cout<<Ans<<"\n";//把最终得到的答案输出
    return 0;
}
```

如果本篇题解对你有帮助的话，麻烦你点一个小小的赞，真是太感谢啦！

---

### 题解 2：题解：AT_abc427_f [ABC427F] Not Adjacent

- 作者：wyyinput（UID 1077933）
- 发布时间：2025-12-25 16:26
- 点赞：2
- 原文链接：https://www.luogu.com.cn/article/h0jli4yg

彻底怒了。

~~赛时没过，死因是同学写的常数太大，导致我否了折半搜索。~~

看到 $1 \le N \le 60$，很容易想到折半搜索。折半搜索就是将数据分成两半，分别搜索，再把答案拼起来。这样时间复杂度变为 $O(2^{\frac{N}{2}})$。这道题因为不能连续，所以跑不到 $O(2^{\frac{N}{2}})$。

怎么拼答案呢？用 map 记下左边选的数的和对 $M$ 取模的每个余数有多少种情况。需要两个 map，一个强制左半边最后一个数必须选，一个强制左半边最后一个数必须不选。右半边 dfs 时直接查询对应值即可。

```cpp line-numbers
#include<bits/stdc++.h>
#define ll long long
#define ptc putchar
#define pii pair<int,int>
#define fi first
#define se second
#define yes puts("Yes");
#define no puts("No");
using namespace std;
const int N=62;
int n,m;
int a[N];
unordered_map<int,int> mp0,mp1;
ll ans;
void dfs1(int now,int sum,bool lst){
	const int mod=m;
	if(now==n/2+1){
		if(lst) ++mp1[sum];
		else ++mp0[sum];
		return;
	}
	if(lst){
		dfs1(now+1,sum,0);
	}
	else{
		dfs1(now+1,sum,0);
		dfs1(now+1,(sum+a[now])%mod,1);
	}
	return;
}
void dfs2(int now,int sum,bool lst,bool fir){
	const int mod=m;
	if(now==n+1){
		if(fir){
			ans+=mp0[(m-sum)%mod];
		}
		else{
			ans+=mp0[(m-sum)%mod];
			ans+=mp1[(m-sum)%mod];
		}
		return;
	}
	if(now==n/2+1){
		dfs2(now+1,(sum+a[now])%mod,1,1);
		dfs2(now+1,sum,0,0);
	}
	else{
		if(lst){
			dfs2(now+1,sum,0,fir);
		}
		else{
			dfs2(now+1,sum,0,fir);
			dfs2(now+1,(sum+a[now])%mod,1,fir);
		}
	}
	return;
}
int main(){
	scanf("%d%d",&n,&m);
	for(int i=1;i<=n;i++) scanf("%d",a+i);
	dfs1(1,0,0);
	dfs2(n/2+1,0,0,0);
	printf("%lld\n",ans);
	return 0;
}
```

[AC 记录](https://atcoder.jp/contests/abc427/submissions/70069492)。

---

### 题解 3：题解：AT_abc427_f [ABC427F] Not Adjacent

- 作者：wcmz（UID 1903831）
- 发布时间：2025-10-17 19:41
- 点赞：2
- 原文链接：https://www.luogu.com.cn/article/34rcq4fw

# abc_427_f题解

 ## 题意分析
  
  
   
   给定一个长度为 $N$ 的整数序列 $A = (a_{1},a_{2},\cdots ,a_{n}) $，明显 $A$ 存在  $2^{n} $ 个子序列（即元素不一定相邻。问有多少个子序列满足以下两个条件：

- 选出来的元素（保留的数字）在原序列 
$A$ 中不相邻。
- 选出来的数字总和是 $M$ 的倍数。

只要元素被取出的位置不同，就可以被当作不同的子序列。

  ## 做法

  考虑爆搜，但是 $N = 60$ 的数据显然行不通

  所以考虑折半搜索，在  $\left [ 1,\frac{n}{2}  \right ]$ 的部分中，用 $dfs$ 搜索出所有可能的总和，然后借助哈希表存储。
  在 $\left [ \frac{n}{2}+1 ,N \right ] $的部分中,同样深搜出所有可能的和，然后存储在哈希表中。
  若当前区间的和为 $S$ ，则必须在左侧区间中找到和为 $M-S$ 的序列。
  ## 代码
  ```cpp
ll a[65];
ll n,m;
unordered_map<ll,ll> mp[2];
ll ans=0;
void dfs1(ll p,ll maxx,ll sum,bool used){
	if(p>maxx){
		mp[used][sum]++;
		return ;
	}
	dfs1(p+2,maxx,(sum+a[p])%m,p==maxx);
	dfs1(p+1,maxx,sum,0);
} 
void dfs2(ll p,ll minn,ll sum,bool used){
	if(p<minn){
		sum=(m-sum)%m;
		if(used){
			ans+=mp[0][sum];
			
		}
		else{
			ans+=mp[0][sum]+mp[1][sum];
		}
		return ;
	
	}
	dfs2(p-2,minn,(sum+a[p])%m,p==minn);
	dfs2(p-1,minn,sum,0);
}
int main(){
	ios::sync_with_stdio(0);
    cin.tie(0);
    cout.tie(0);
    cin>>n>>m;
    for(int i=1;i<=n;++i){
    	cin>>a[i];
	}
	if(n==1){
		if(a[1]%m==0){
			cout<<2;
		}
		else{
			cout<<1;
		}
		return 0;
	}
	dfs1(1,n/2,0,false);
	dfs2(n,n/2+1,0,false);
	cout<<ans;
	
    


}
```
还是挺简单的呢

---

### 题解 4：题解：AT_abc427_f [ABC427F] Not Adjacent

- 作者：zhangxiaoyu008（UID 461043）
- 发布时间：2025-10-17 15:22
- 点赞：2
- 原文链接：https://www.luogu.com.cn/article/nhneh3sk

发现 $N \le 60$。

而总方案数可以 $\text{DP}$ 出来，发现其实就是斐波那契数列。

而 ${1.618}^{60} \approx 3.46 \times 10^{12}$

BUT 学过搜索的人发现这可以很显然的变成 **meet in the middle + two pointers**，于是就做完了。

时间复杂度：$\Omicron((1.618)^{\displaystyle \frac{n}{2}})$。

${1.618}^{30} \approx 1.86 \times 10^6$ 可过。

:::info[$\large{\mathbf{Code}}$]{open}
```cpp line-numbers
#include <bits/stdc++.h>
using namespace std;
typedef long long LL;
const int N = 65, M = 2e6 + 5;
int n, val, k, w[N], a[2][M], b[2][M], topa[2], topb[2];
LL res;
void dfs1(int u, bool f, int s) {
	if(u == k) {
		a[f][topa[f]] = s;
		topa[f] ++;
		return;
	}
	dfs1(u + 1, false, s);
	if(!f) {
		int v = s + w[u];
		if(v >= val) v -= val;
		dfs1(u + 1, true, v);
	}
}
void dfs2(int u, bool f, int s) {
	if(u == k - 1) {
		b[f][topb[f]] = s;
		topb[f] ++;
		return;
	}
	dfs2(u - 1, false, s);
	if(!f) {
		int v = s + w[u];
		if(v >= val) v -= val;
		dfs2(u - 1, true, v);
	}
}
void work(int *a, int *b, int n, int m) {
	int j = m - 1, last = 0, cnta = 0, cntb = 0;
	for(int i = 0; i < n; i ++)
		if(!a[i])
			cnta ++;
	for(int i = 0; i < m; i ++)
		if(!b[i])
			cntb ++;
	res += (LL)cnta * cntb;
	for(int i = 0; i < n; i ++) {
		if(!a[i]) continue;
		if(a[i] == a[i - 1]) {
			res += last;
			continue;
		}
		last = 0;
		while(j >= 0 && a[i] + b[j] >= val) {
			if(a[i] + b[j] == val) last ++;
			j --;
		}
		res += last;
	}
}
int main()
{
	scanf("%d%d", &n, &val);
	for(int i = 1; i <= n; i ++) scanf("%d", &w[i]);
	if(n == 1) {
		if(w[1]) puts("1");
		else puts("2");
		return 0;
	}
	k = n / 2 + 1;
	dfs1(1, 0, 0), dfs2(n, 0, 0);
	sort(a[0], a[0] + topa[0]);
	sort(b[0], b[0] + topb[0]);
	sort(a[1], a[1] + topa[1]);
	sort(b[1], b[1] + topb[1]);
	for(int i = 0; i < 2; i ++)
		for(int j = 0; j < 2; j ++)
			if(!i || !j)
				work(a[i], b[j], topa[i], topb[j]);
	printf("%lld\n", res);
	return 0;
}
```

---

### 题解 5：题解：[ABC427F] Not Adjacent

- 作者：dongzirui0817（UID 905593）
- 发布时间：2025-10-12 12:29
- 点赞：2
- 原文链接：https://www.luogu.com.cn/article/cei4otgs

先来思考一些子问题。

- - -

### $N \le 30$，$M \le 10^5$

这时可以直接 $dp$。

**状态**：$dp_{i,j,0/1}$ 表示当前看了前 $i$ 个数，选的数之和模 $M$ 为 $j$，第 $i$ 个数有没有选的方案数。

**初始化**：$dp_{0,0,0}\gets 1$。

**转移**：$dp_{i,j,0} \gets dp_{i-1,j,0}+dp_{i-1,j,1}$，$dp_{i,j,1}\gets dp_{i-1,(j-A_i)\bmod M,0}$。

**答案**：$dp_{N,0,0}+dp_{N,0,1}$。

- - -

### $N \le 30$，$M \le 10^9$

这时不能像上面一样 $dp$ 了。但按照人类直觉，有意义的状态数实际不多。所以考虑记忆化搜索。

当然，要是 $N \le 20$ 就不用人类直觉了。这里记忆化搜索跟上面有点区别，目的是为了正解跑得更快，而且也更好写。这里的代码是递推，很抽象，我也不知道怎么讲清楚。

```cpp
#include <bits/stdc++.h>
using namespace std;
typedef long long ll;

int n, m, a[70];
map <pair <int, int>, int> dp;
// dp_{j,0/1}：表示选的所有数之和 mod M = j，最后一个数选不选
// 第二维是为了正解

inline void dfs(int x, int p) {
	if (x > n) {++dp[{p, 0}]; return;}
	// 不得不不选（语文之三重否定句）
	if (x == n) {
		++dp[{p, 0}];
		++dp[{(p + a[x]) % m, 1}];
		// A_N 的情况特殊判，可选可不选
		return;
	}
	dfs(x + 1, p);
	dfs(x + 2, (p + a[x]) % m);
	// 把它们加起来
}

int main() {
	cin >> n >> m;
	for (int i = 1 ; i <= n ; i++) cin >> a[i];
	dfs(1, 0);
	cout << dp[{0, 0}] + dp[{0, 1}] << endl;
	return 0;
}
```

### $N \le 60$，$M \le 10^9$

显然的双向 DFS。不会的读者可以去学了。设 $mid = ⌊\frac N 2⌋$。

对 $[1,mid]$ 正着搜，设搜出的是 $dp$；对 $[mid + 1, N]$ 倒着搜，设搜出的是 $dp2$。对两次搜的结果进行合并。

合并时枚举正着搜搜出的答案，设是 $dp_{i,j}$。

则贡献是 $dp_{i,j} \cdot dp2_{M-i,0}$。如果 $j=0$，那么有额外贡献 $dp_{i,0} \cdot dp2_{M-i,1}$。

那就做完了，用 map 存 $dp$ 和 $dp2$ 即可。设 $F_i$ 为斐波那契数列的第 $i$ 项。这里定义 $F_0=F_1=1$，则显然 $dp$ 的状态个数为 $2F_{mid}+F_{mid-1}$，浅浅一算发现不超过 $2\times 10^6$。

那么时间复杂度 $O(V \log V)$，其中 $V = 2F_{mid} + F_{mid -1}$。但常数很大，极限通关。

[Submission](https://atcoder.jp/contests/abc427/submissions/70056752)

记得 map 类的查询先 count 一下，不然会慢很多。

如果你被卡常，可以把 map 改成 unmap。但 unmap 不支持 pair，把 pair 用哈希转成 int 即可。  
当然，如果你是常数哥，还可以基数排序加双指针，map 改成 vector。

---

### 题解 6：[ABC427F] Not Adjacent

- 作者：Genius_Star（UID 979266）
- 发布时间：2026-04-02 15:40
- 点赞：1
- 原文链接：https://www.luogu.com.cn/article/2x945qv0

奶龙题，场切了。

### 思路：

看到 $n \le 60$ 考虑折半搜索。

注意到不能选相邻的，你算 dp 一下方案数 $n = 30$ 的时候是很小的，大概只有 $2178309$。

于是一边用 `unordered_map` 存所有情况，另外一边查 $m - a$ 的出现次数即可（注意要看选 $\lfloor \frac{n}{2} \rfloor, \lfloor \frac{n}{2} \rfloor + 1$ 的情况）。

时间复杂度是 $O(T \log T)$，其中 $T \le 2178309$。

### 完整代码：

```cpp
 #include<bits/stdc++.h>
#define lowbit(x) x & (-x)
#define ls(k) k << 1
#define rs(k) k << 1 | 1
#define fi first
#define se second
#define ctz(x) __builtin_ctz(x)
#define popcnt(x) __builtin_popcount(x)
#define open(s1, s2) freopen(s1, "r", stdin), freopen(s2, "w", stdout);
using namespace std;
typedef __int128 __;
typedef long double lb;
typedef double db;
typedef unsigned long long ull;
typedef long long ll;
const int N = 61;
inline ll read(){
    ll x = 0, f = 1;
    char c = getchar();
    while(c < '0' || c > '9'){
        if(c == '-')
          f = -1;
        c = getchar();
    }
    while(c >= '0' && c <= '9'){
        x = (x << 1) + (x << 3) + (c ^ 48);
        c = getchar();
    }
    return x * f;
}
inline void write(ll x){
	if(x < 0){
		putchar('-');
		x = -x;
	}
	if(x > 9)
	  write(x / 10);
	putchar(x % 10 + '0');
}
ll ans;
int n, m;
int a[N], num[2];
unordered_map<int, int> mp[2][2];
inline void dfs(int pos, int end, int sum, bool flag, int id, bool now){
    if(pos >= end){
        ++mp[now][flag][sum];
        ++num[now];
        return ;
    }
    dfs(pos + 1, end, sum, flag, id, now);
    dfs(pos + 2, end, (sum + a[pos]) % m, flag | (pos == id), id, now);
}
int main(){
    n = read(), m = read();
    for(int i = 1; i <= n; ++i)
      a[i] = read();
    dfs(1, (n >> 1) + 1, 0, 0, (n >> 1), 0);
    dfs((n >> 1) + 1, n + 1, 0, 0, (n >> 1) + 1, 1);
    // cerr << num[0] << ' ' << num[1] << '\n';
    for(auto t : mp[0][0]){
        int need = (m - t.fi) % m;
        ans += 1ll * (mp[1][0][need] + mp[1][1][need]) * t.se; 
    }
    for(auto t : mp[0][1]){
        int need = (m - t.fi) % m;
        ans += 1ll * mp[1][0][need] * t.se;
    }
    write(ans);
    return 0;
}
```

---

### 题解 7：题解：AT_abc427_f [ABC427F] Not Adjacent

- 作者：CommandSR（UID 844860）
- 发布时间：2025-11-26 14:00
- 点赞：1
- 原文链接：https://www.luogu.com.cn/article/5sahfbwq

## Solution

直接 DFS 是简单的。

$N\le 60$ 考虑折半搜索。先对左半边搜索，为了满足相邻的不能同时选的限制，需要在状态中多记一维当前这一位有没有选。记 $f_{op,sum}$ 为搜完左半边，最后一位有没有选，模 $m$ 为 $sum$ 的方案数。搜到出口的时候计入状态，可以用 `unordered_map` 存状态。

然后搜右半边，从右向左搜，到终点的时候假设当前状态是 $(op,s)$，那么：

- 若 $op=0$，可以和 $f_{0,m-s}$ 和 $f_{1,m-s}$ 合并。

- 若 $op=1$，只能和 $f_{0,m-s}$ 合并。

这里的“合并”就是直接计入答案。

从表面上看这样是 $O(2^{30})$ 级别的，但是因为相邻不能选，所以实际上是 $O(2^{15})$ 级别的。


## Code

```cpp
int n, mod, a[70], L, R, ans;
unordered_map<int,int> f[2];
void DFS1(int u, bool op, int sum) {
	if (u > L) {
		f[op][sum]++;
		return;
	}
	if (!op) DFS1(u+1, 1, (sum+a[u])%mod);
	DFS1(u+1, 0, sum);
}
void DFS2(int u, bool op, int sum) {
	if (u > R) {
		if (!op && f[1].count((mod-sum)%mod)) ans += f[1][(mod-sum)%mod];
		if (f[0].count((mod-sum)%mod)) ans += f[0][(mod-sum)%mod];
		return;
	}
	if (!op) DFS2(u+1, 1, (sum+a[n-u+1])%mod);
	DFS2(u+1, 0, sum);
}
signed main() { 
	FIO
	cin >> n >> mod; L = n/2, R = n-L;
	F(i, 1, n) cin >> a[i];
	DFS1(1, 0, 0), DFS2(1, 0, 0);
	cout << ans << '\n';
    return 0;
}
```

---

### 题解 8：题解：AT_abc427_f [ABC427F] Not Adjacent

- 作者：WangMouHongKe（UID 1277129）
- 发布时间：2025-10-20 20:42
- 点赞：1
- 原文链接：https://www.luogu.com.cn/article/96gu13xr

# 题目简述  
从长度为 $N$ 的整数数组 $A$ 中选出**不连续**的子序列，使得这个子序列数字之和是 $M$ 的倍数，有多少个子序列满足要求？  

### 数据特点：  
+ $1\le N\le60$
+ $1\le M\le10^9$
+ $\text{对于 }i\in [1..N]\text{ 有 }0 \le A_i \le M$
+ 输入均为整数
  
# 做法一：方案数 DP 
令 $dp_{i,j}$ 表示处理到前 $i$ 个数字，所选数字之和取模 $M$ 为 $j$ 的方案数，那么答案就是 $dp_{N,0}$，状态转移方程为 
$$
dp_{i,j} = dp_{i - 2,(j - A_i + M) \bmod M} + dp_{i - 1,j - 1}
$$ 
，边界是 $dp_{0,0} = dp_{-1,0} = 1$。时间复杂度为 $\Theta(NM)$，空间复杂度为 $\Theta(NM)$ ，可以将空间复杂度优化，但仍会 TLE 并 MLE。
# 做法二：搜索
无脑开搜！时间复杂度为 $\Theta(2^N)$，喜提 TLE。
# 做法三：折半搜索
~~关于搜索比 DP 快~~  
折半搜索的时间复杂度**约**（蒟蒻不会算）是 $\Theta(2^{\frac{N}{2}})$。时间有点悬，但是别忘了一样~~妙妙道具~~神器：剪枝！当我们在运行 DFS 时选了一个数，就直接跳两个数继续搜即可。具体怎么实现在代码里。
```
//Alice ：这个代码会 CE 吗？
//Bob   ：你猜。
//I     ：你们两个玩游戏关我什么事？
#include <iostream>
#include <unordered_map>
using namespace std;
int n, a[65], m;
long long ans;
unordered_map<int,int> mp1[2],mp2[2];
void dfs1(int now, int sum) {
	if (now == n / 2 + 1) mp1[0][sum]++;
	else if (now == n / 2 + 2) mp1[1][sum]++;
	else {
		dfs1(now + 1, sum);
		dfs1(now + 2, (sum + a[now]) % m);
	}
}
void dfs2(int now, int sum) {
	if (now > n) mp2[0][sum]++;
	else {
		dfs2(now + 1, sum);
		dfs2(now + 2, (sum + a[now]) % m);
	}
}
void dfs3(int now, int sum) {
	if (now > n) mp2[1][sum]++;
	else {
		dfs3(now + 1, sum);
		dfs3(now + 2, (sum + a[now]) % m);
	}
}
int main() {
	ios_base::sync_with_stdio(0);
	cin.tie(0);
	cout.tie(0);
	cin >> n >> m;
	for (int i = 1; i <= n; ++i)
		cin >> a[i];
	dfs1(1, 0);
	dfs2(n / 2 + 2,0);
	dfs3(n / 2 + 3,a[n / 2 + 1]);
    //mp1表示左半部分的方案数，mp2表示右半部分。mp1[0]表示不选左半边最后一个的方案数，mp1[1]相反；mp2[0]表示不选右半边第一个的方案数，mp2[1]也相反。
	for (auto c:mp1[0])
		ans += (long long)(c.second) * mp2[0][(m - c.first) % m];
	
	for (auto c:mp1[0])
		ans += (long long)(c.second) * mp2[1][(m - c.first) % m];
	
	for (auto c:mp1[1])
		ans += (long long)(c.second) * mp2[0][(m - c.first) % m];
	
	cout << ans;
}
```
# 后话
个人感觉是最简单的 ABC 的 F 题。E 题反而没有做出来。代码算常量大，用了 $2716$ 毫秒。
# UPD
+ 2025/10/24：使用正常 DFS 时不会爆栈，删除关于爆栈的部分，并删除了一个多余空格。

---

### 题解 9：题解：AT_abc427_f [ABC427F] Not Adjacent

- 作者：dong0717（UID 1115541）
- 发布时间：2025-10-18 07:45
- 点赞：1
- 原文链接：https://www.luogu.com.cn/article/0wgrxfzi

我们读完题，发现本题 $n \le 60$ 的数据范围，不拿想到折半搜索。

因为题目中要求相邻的两个数不能同时选，这就意味着搜索的方案数会大大减少。根据插板法，在 $n \le 30$ 的时候合法的方案数为 $\sum_{i = 0}^{15} \begin{pmatrix} 30-i+1 \\ i \end{pmatrix}$，计算后我们发现这个数大概为 $2 \times 10^6$，这意味着在 $n \le 30$ 时，暴力搜索可以过的。

接下来，我们把前一半数搜索的答案的余数存到一个桶里面，这里可以用 `unordered_map`，然后搜索后一半数，我们搜索出的答案的余数后，和前一半的答案进行合并，并且前一半的最后一个数和后一半的第一个数不能同时选，统计一下答案就做完了。

具体的，我们令后一半数搜索出的答案的余数为 $r$，$d_{k,0}$ 表示前一半答案为 $k$，且没选最后一个数的方案数，$d_{k,1}$ 表示前一半答案为 $k$，且选了最后一个数的方案数：

- 如果后一半第一个数没有选答案就加上 $d_{M-r,0}+d_{M-r,1}$，特别的，如果 $r$ 为 $0$，答案加上 $d_{0,1}+d_{0,0}$。
- 如果后一半第一个数被选了答案就加上 $d_{M-r,0}$，特别的，如果 $r$ 为 $0$，答案加上 $d_{0,0}$。

## 代码

```cpp
#include<bits/stdc++.h>
#define code using
#define by namespace
#define dong0717 std;
code by dong0717
#define int long long
const int N=65;
int a[N],n,m,f1[N],f2[N];
unordered_map<int,int> mp[2];
void dfs1(int x,int sum){//搜索前一半并存放答案
	if(x==n/2+1){
		mp[f1[n/2]][sum]++;
		return ;
	}
	if(f1[x-1]==0){
		f1[x]=1;
		dfs1(x+1,(sum+a[x])%m);
		f1[x]=0;
	}
	dfs1(x+1,sum);
}
int ans=0;
void dfs2(int x,int sum){//搜索后一半并统计答案
	if(x==n+1){
		if(f2[n/2+1]==0){//没选后一半第一个数，那么前一半最后一个数可选可不选
            if(mp[0].count(m-sum))
    			ans+=mp[0][m-sum];
            if(mp[1].count(m-sum))
            	ans+=mp[1][m-sum];            	
            if(sum==0){//余数为0的情况需要特殊处理
	            if(mp[0].count(0))
	    			ans+=mp[0][0];
	            if(mp[1].count(0))
	            	ans+=mp[1][0];  
			}
        }
		else{//选了后一半第一个数，那么前一半最后一个数只能不选
            if(mp[0].count(m-sum))
    			ans+=mp[0][m-sum];           	
            if(sum==0){//同样特殊处理
	            if(mp[0].count(0))
	    			ans+=mp[0][0]; 
			}
        }
        return ;
	}
	if(f2[x-1]==0){
		f2[x]=1;
		dfs2(x+1,(sum+a[x])%m);
		f2[x]=0;
	}
	dfs2(x+1,sum);
}
void solve(){
    cin>>n>>m;
    for(int i=1;i<=n;i++)
        cin>>a[i];
    dfs1(1,0);
    dfs2(n/2+1,0);
    cout<<ans;
}
signed main(){
	ios::sync_with_stdio(0);
	cin.tie(0),cout.tie(0);
	int t=1;
	while(t--)
		solve();
	return 0;
}
```

---

### 题解 10：题解：AT_abc427_f [ABC427F] Not Adjacent

- 作者：fish_love_cat（UID 754021）
- 发布时间：2025-10-18 01:14
- 点赞：1
- 原文链接：https://www.luogu.com.cn/article/ty5895fu

我真是彻底怒了，没开 `umap` 的下场。赛后 5min 被提醒才过的题。

---

一眼看出来完全不会做。

发现 $n\le 60$，疑似启示暴力。

但是正常的搜子也冲不掉啊。这个数据范围砍一半就差不多了。

诶诶，于是很自然的想到了折半。

我们把这个东西前面一半搜一遍，各余数方案数开桶存了。

后面一半依法炮制，然后用桶中的数互相查询来求方案数。

剩下一个核心问题，前后两半的首尾不能同时选。

其实也是好做的，我们第一遍跑的时候在中间挖个空不选，这样就不会有影响，后面再求选择这个数的方案数即可。

而后面这个问题由于有一个必选，于是相当于中间有三个空，一样用上面的做法即可。

这样就好做了。

```cpp
#include<bits/stdc++.h>
#define mk make_pair
#define pb push_back
#define mod 998244353
#define int long long
using namespace std;
int a[65];
int n,m,ans;
unordered_map<int,int>mp[2];
void dfs(int x,int bd,int sum,int op){
    mp[op][sum%m]++;
    for(int i=x+2;i<=bd;i++)
    dfs(i,bd,(sum+a[i])%m,op);
}
void dfs(int x,int sum){
    if(x>n)ans+=(sum%m==0);
    else dfs(x+2,sum+a[x]),dfs(x+1,sum);
}
void solve(){
    cin>>n>>m;
    for(int i=1;i<=n;i++)
    cin>>a[i];
    if(n<=5){
        dfs(1,0);
        cout<<ans;
        return;
    }
    dfs(-1,n/2,0,0);
    dfs(n/2,n,0,1);
    for(auto i:mp[0]){
        ans+=i.second*mp[1][(m-i.first)%m];
    }
    mp[0].clear();
    mp[1].clear();
    dfs(-1,n/2-1,a[n/2+1],0);
    dfs(n/2+1,n,0,1);
    for(auto i:mp[0]){
        ans+=i.second*mp[1][(m-i.first)%m];
    }
    cout<<ans;
}
signed main(){
    int t=1;
    // cin>>t;
    while(t--)solve();
    return 0;
}
// 明明才刚发生危险的事故，所有人却不发一语，望著那副惨状。
// 在生死界线变得暧昧的紫色时光中，金属块好似跨越了死亡界线而沉默，大家都只是静静地看著。

// 莱耶尔市于今日，仍静静地朝著死亡趋近。
```

---

### 题解 11：题解 [ABC427F] Not Adjacent

- 作者：cjh20090318（UID 577880）
- 发布时间：2025-10-16 17:31
- 点赞：1
- 原文链接：https://www.luogu.com.cn/article/uthxvce8

折半搜索练习题。

## 分析

$M$ 较大，此时不能直接进行动态规划。$N$ 是一个不太大也不小的数，直接搜索所有方案肯定不可行。

尝试将其折半，因为选择要求方案不相邻，方案数可以直接用 $\binom{30}{15} < 2\times 10^8$ 估算，当然也可以精细计算。

具体精细计算的方式为，抽象为小球与盒子模型，即 $n$ 个相同小球中选择任意个不相邻小球的方案数。

对于 $n$ 个小球中选择不相邻 $k$ 个的情况，根据组合意义，先放 $n-k$ 个小球，再将 $k$ 个小球插入 $n-k+1$ 个空中的方案数。所以总的方案数为 $\sum\limits_{k=0}^n \binom{n-k+1}{k}$。

当 $n = \frac N 2 = 30$ 时，上式小于 $3 \times 10^6$，在可接受范围内。

设 $f_{0/1,r}$ 表示左半部分是否选择边缘，且选择元素和余数为 $r$ 时的方案数。

左边搜索预处理后对右半部分搜索进行方案计算：

- 当前余数为 $0$，那么右半部分可以不选左半部分，也可以选择左半为 $0$ 部分，右半部分如果选边界则左边只能不选，否则可选可不选。
- 当前余数为 $r\ (r>0)$，那么右半部分选择左半为 $M-r$ 部分，右半部分如果选边界则左边只能不选，否则可选可不选。

具体实现参考代码。

## 代码

```cpp
//the code is from chenjh
#include<bits/stdc++.h>
using namespace std;
typedef long long LL;
int n,m,a[61],d;
LL ans=0;
unordered_map<int,LL> f[2];
void dfs(const int i,const int r){//左半部分搜索。
	++f[i==d][r];//是否选择边界。
	for(int j=i+2;j<=d;j++) dfs(j,(r+a[j])%m);//枚举下一个选择位置。
}
void efs(const int i,const int r){//右半部分搜索。
	if(i==d+1) f[0].count((m-r)%m)&&(ans+=f[0][(m-r)%m]);//已经到达边界，左半部分边界必须不选。
	else f[0].count((m-r)%m)&&(ans+=f[0][(m-r)%m]),f[1].count((m-r)%m)&&(ans+=f[1][(m-r)%m]);//非边界，左半部分边界可选可不选。
	if(!r) ++ans;//余数为 0 可不选左半部分。
	for(int j=i-2;j>d;--j) efs(j,(r+a[j])%m);
}
int main(){
	scanf("%d%d",&n,&m),d=n>>1;
	for(int i=1;i<=n;i++) scanf("%d",&a[i]);
	if(n==1) return printf("%d\n",1+!a[1]),0;
	for(int i=1;i<=d;i++) dfs(i,a[i]);
	for(int i=n;i>d;--i) efs(i,a[i]);
	printf("%lld\n",ans+f[0][0]+f[1][0]+1);//加上全为空、左半部分是否选边界余数为 0 的部分。
	return 0;
}
```

---

### 题解 12：题解：AT_abc427_f [ABC427F] Not Adjacent

- 作者：light_searcher（UID 724648）
- 发布时间：2025-10-16 18:38
- 点赞：1
- 原文链接：https://www.luogu.com.cn/article/j6or47jz

一个经典结论，从 $n$ 个物品中选出 $k$ 个不相邻物品的方案数为 $\binom{n-k+1}{k}$，证明考虑其等价于有 $n-k+1$ 个空，要把 $k$ 个物品插入到其中。

考虑折半搜索，其中一半的合法状态数最多为 $\sum \limits_{i=0}^{15} \binom{30-i+1}{i}$，计算之后发现这个数大概在 $2 \times 10^6$ 左右，证明折半搜索是对的。

代码：

```cpp
#include<bits/stdc++.h>
#define int long long
using namespace std;
const int N=65;
int n,L,R,ans,m;
int sum,a[N];
unordered_map<int,int>mp[2];
void dfs1(int x,int lst){
	if(x==L+1){
		mp[lst][sum%m]++;
		return;
	}
	if(lst!=1){
		sum+=a[x];
		dfs1(x+1,1);
		sum-=a[x];
	}
	dfs1(x+1,0);
}
void dfs2(int x,int lst){
	if(x==R+1){
		if(lst) ans+=mp[0][(-sum%m+m)%m];
		else{
			ans+=mp[0][(-sum%m+m)%m];
			ans+=mp[1][(-sum%m+m)%m];
		}
		return;
	}
	if(lst!=1){
		sum+=a[n-x+1];
		dfs2(x+1,1);
		sum-=a[n-x+1];
	}
	dfs2(x+1,0);
}
signed main(){
	ios::sync_with_stdio(0);
	cin.tie(0);cout.tie(0);
	cin>>n>>m;
	for(int i=1;i<=n;i++) cin>>a[i];
	if(n==1){
		if(!a[1]) cout<<2<<'\n';
		else cout<<1<<'\n';
		return 0;
	}
	L=n/2,R=n-n/2;
	dfs1(1,0);
	dfs2(1,0);
	cout<<ans<<'\n';
	return 0;
}

---

### 题解 13：题解：AT_abc427_f [ABC427F] Not Adjacent

- 作者：jianghz（UID 928326）
- 发布时间：2025-10-16 12:33
- 点赞：1
- 原文链接：https://www.luogu.com.cn/article/5fy4nzwt

折半搜索。

把数组分成两半，左边用 dfs 算出所有可能的答案，右边算到最后统计答案，但是需要特判中间的两个是否挨着。

```cpp
#include <bits/stdc++.h>
using ll = long long;
constexpr int N = 65;
ll n, m, a[N], ans;
std::unordered_map < ll, ll > mp[2];
void dfs1(int p, int mx, int sum, bool limit)
{
    if (p > mx){
        mp[limit][sum]++;
        return;
    }
    dfs1(p + 2, mx, (sum + a[p]) % m, p == mx);
    dfs1(p + 1, mx, sum, 0);
}

void dfs2(int p, int mn, int sum, bool limit)
{
    if (p < mn){
        if (limit)
            ans += mp[0][(m - sum) % m];
        else
            ans += mp[0][(m - sum) % m] + mp[1][(m - sum) % m];
        return;
    }
    dfs2(p - 2, mn, (sum + a[p]) % m, p == mn);
    dfs2(p - 1, mn, sum, 0);
}
int main()
{
    std::cin >> n >> m;
    for (int i = 1; i <= n; i++)
        std::cin >> a[i];
    if (n == 1){
        if (a[1] % m == 0)
            std::cout << 2;
        else std::cout << 1;
        std::cout << std::endl;
        return 0;
    }
    int mid = n / 2;
    dfs1(1, mid, 0, 0);
    dfs2(n, mid + 1, 0, 0);
    std::cout << ans << std::endl;
}
```

---

### 题解 14：ABC427 F - Not Adjacent 题解

- 作者：weilycoder（UID 818693）
- 发布时间：2025-10-12 09:29
- 点赞：0
- 原文链接：https://www.luogu.com.cn/article/inezhf8o

感觉是折半搜索板子，但是我不记得折半搜索应该是啥难度了，所以没有建议难度。

重述一遍题意：

> 给定一个长为 $N$ 的序列，需要从序列中选出若干不相邻的数，使得总和可以被 $M$ 整除，求方案数。

想了 10s 后可以发现 DP 不太有前途，又因为 $N$ 较小，因此可以考虑暴力搜索。

但是 $N\leqslant 60$，直接暴力搜索是不可接受的。

考虑折半搜索，即将序列分成两半，分别搜索，最后合并。

设 $S\left(n\right)$ 表示序列长度为 $n$ 时的选择方法数，则我们可以做到 $\mathcal O\left(S\left(\frac{n}{2}\right)\log S\left(\frac{n}{2}\right)\right)$，其中 $\log$ 项是排序 + 二分带来的，理论上可以使用哈希表干掉，因此后文中我们忽略这一项，记作 $\mathcal {O^{\ast}}\left(S\left(\frac{n}{2}\right)\right)$。

这个 $S\left(n\right)$ 显然是 $\mathcal O\left(2^{n}\right)$ 的，但不是 $\Omega\left(2^{n}\right)$ 的，实际上，容易分析出来，$S\left(n\right)=\mathcal \Theta\left(\left(\frac{1+\sqrt{5}}{2}\right)^{n}\right)$。更精确地，实际上 $S\left(n\right)$ 就是第 $n+1$ 项斐波那契数（$F_{0}=0,F_{1}=1$）。

证明应该是容易的，如果管理没给我打回来，就留给读者自证了。

把根式近似算一下，得到复杂度是 $\mathcal{O^{\ast}}\left(1.27202^{n}\right)$ 的，基本上可以接受。

贴一下代码吧。

:::info[代码]
```cpp
#include <bits/stdc++.h>
using namespace std;

void solve(size_t cur, size_t end, uint64_t val, uint64_t M,
           const vector<uint64_t> &arr, vector<pair<uint64_t, bool>> &ans) {
  if (cur < end)
    ans.emplace_back(val % M, false);
  else if (cur == end)
    return ans.emplace_back(val % M, false), void();
  else
    return ans.emplace_back(val % M, true), void();
  for (size_t i = cur; i < end; ++i)
    solve(i + 2, end, val + arr[i], M, arr, ans);
}

int main() {
  cin.tie(nullptr)->sync_with_stdio(false);
  size_t n;
  uint64_t m;
  cin >> n >> m;

  vector<uint64_t> arr(n);
  for (size_t i = 0; i < n; ++i)
    cin >> arr[i];

  size_t mid = n >> 1;
  reverse(arr.begin() + mid, arr.end());
  vector<pair<uint64_t, bool>> lans, rans;
  solve(0, mid, 0, m, arr, lans);
  solve(mid, n, 0, m, arr, rans);
  sort(rans.begin(), rans.end());

  uint64_t count = 0;
  for (const auto &[val, has_end] : lans) {
    uint64_t target = val == 0 ? 0 : m - val;
    if (has_end)
      count += upper_bound(rans.begin(), rans.end(), make_pair(target, false)) -
               lower_bound(rans.begin(), rans.end(), make_pair(target, false));
    else
      count += upper_bound(rans.begin(), rans.end(), make_pair(target, true)) -
               lower_bound(rans.begin(), rans.end(), make_pair(target, false));
  }

  cout << count << '\n';

  return 0;
}
```
:::

:::info[AI 的使用情况]
问了问 deepseek $\mathcal{O^{\ast}}\left(\cdot\right)$ 的使用，他跟我说这个东西用在复杂度表示中省略复杂度的多项式项。
:::

---

### 题解 15：题解：AT_abc427_f [ABC427F] Not Adjacent

- 作者：Network_Flow（UID 673517）
- 发布时间：2025-10-19 18:10
- 点赞：0
- 原文链接：https://www.luogu.com.cn/article/b1oj3q8q

题意简述：选出 $A$ 的子序列，使其满足：被选中的元素在 $A$ 中不相邻且元素的总和是 $M$ 的倍数，求方案数。

$m$ 很大，无法 dp。但是观察到 $n \le 60$，考虑使用折半搜索。

::::info[复杂度证明]
总情况数可以用下列式子表示：
$$f_i=f_{i-1}+f_{i-2}(i>2)$$
观察到这是斐波那契数列的形式，第 $n$ 项即为 $(\frac{1+\sqrt 5}{2})^n$。搜索时间复杂度约为 $O(1.618^n)$。所以折半搜索复杂度 $O(1.618^{\frac{n}{2}})$，可以接受。
::::

对于左半边，保存 $f_{0/1,r}$ 表示最右边选/不选，模 $M$ 余数为 $r$ 的方案数；对于右半边，由于要凑总和，所以右边余数应为 $M-r$。若最左边不选，则可以累加 $f_{0,M-r}+f_{1,M-r}$，若选，则累加答案为 $f_{0,M-r}$。

实现很简单。注意卡常，`map` 会 T。要用 `unordered_map`。
```cpp
#include <iostream>
#include <cstdio>
#include <unordered_map>
#define ll long long
#define N 65
#define INF (ll)1e18
#define PII pair<ll, ll>
#define lowbit(x) x&(-x)

using namespace std;
inline ll rd(){
    ll res=0, f=1;
    char ch=getchar();
    while(ch<'0'||ch>'9'){if(ch=='-') f=-1;ch=getchar();}
    while(ch>='0'&&ch<='9') res=(res<<3)+(res<<1)+(ch^48), ch=getchar();
    return (f>0?res:-res);
}
ll n, m, a[N], l, r, sum, ans;
unordered_map<ll, ll> s[2];
void dfs1(ll x, bool f){
    if(x==l+1) return s[f][sum%m]++, void();
    if(!f) sum+=a[x], dfs1(x+1, 1), sum-=a[x];
    dfs1(x+1, 0);
}
void dfs2(ll x, bool f){
    if(x==r+1){
        if(!f) ans+=s[1][(-sum%m+m)%m];
        ans+=s[0][(-sum%m+m)%m];
        return;
    }
    if(!f) sum+=a[n-x+1], dfs2(x+1, 1), sum-=a[n-x+1];
    dfs2(x+1, 0);
}
int main(){
    n=rd(), m=rd();
    for(int i=1; i<=n; i++) a[i]=rd();
    l=n/2, r=n-n/2;
    dfs1(1, 0), dfs2(1, 0);
    printf("%lld\n", ans);

    return 0;
}
```

---

### 题解 16：ABC427F

- 作者：lzyqwq（UID 539211）
- 发布时间：2025-10-11 21:05
- 点赞：0
- 原文链接：https://www.luogu.com.cn/article/onppbnez

没打选手口胡了一下。

::::info[题意]
给出长度为 $n$ 的序列，求有多少个子序列满足下标在原序列中不相邻，且和是 $m$ 的倍数。

$n\le 60$，$m\le 10^9$。
::::

有一种折半搜索的冲动，但是发现 $2^\frac{n}{2}$ 好像大了点。冷静分析一下，考虑把序列以 $2$ 为块长分块，每个块内最多选一个数，所以实际上每一半的搜索量至多是 $3^{\frac{n}{4}}$，发现这个不是很大，然后直接搜就完了。

---

### 题解 17：题解：AT_abc427_f [ABC427F] Not Adjacent

- 作者：Aurelia_Veil（UID 1717150）
- 发布时间：2025-10-18 14:03
- 点赞：0
- 原文链接：https://www.luogu.com.cn/article/8r8lxc12

# 题解：AT\_abc427\_f \[ABC427F] Not Adjacent

折半搜索好题，但是因为一直在做第五题然后没做。

首先搜索前半个数组，使用搜索，最后存储起来答案。答案存储还要考虑最后一位是否使用，以便与后半部分进行拼接，防止前半部分和后半部分相邻。代码应该很好写：

```cpp
unordered_map<int,int>t[3];
bool f[N];//是否使用，用来判断是否相邻
void dfs(int k,int sum){
	if(k>=n/2+1){
		if(f[n/2]==1){//如果前半部分最后一位使用过
			t[1][sum]++;
		}else{
            t[0][sum]++;
        }
		return;
	}
	dfs(k+1,sum);
	if(f[k-1]==1){//判断是否相邻
		return;
	}
	f[k]=1;
	dfs(k+1,(sum+a[k])%m);//搜索
	f[k]=0;
}
```

调用代码：

```cpp
dfs(1,0);
```

后半部分几乎不变，只需要改变最后的统计答案即可，代码好写：

```cpp
int ans;//统计答案 
void dfs2(int k,int sum){
	if(k>=n+1){
		if(f[n/2+1]==0){//如果后半部分第一个使用过 
			ans+=t[1][(m-sum)%m]; 
		}
		ans+=t[0][(m-sum)%m];//不管什么情况，都要统计前半部分最后一个没有使用的情况 
		return;
	}
	dfs2(k+1,sum);
    if(f[k-1]==1){//判断是否相邻 
        return;
    }
	f[k]=1;
	dfs2(k+1,(sum+a[k])%m);
	f[k]=0;
}
```

调用代码：

```cpp
dfs2(n/2+1,0);
```

最终加上其他部分，就可以轻松写出完整代码：

```cpp
#include<bits/stdc++.h>
using namespace std;
#define int long long
const int N=71;
int n,m;
int a[N];
unordered_map<int,int>t[3];
bool f[N];
void dfs(int k,int sum){
	if(k>=n/2+1){
		if(f[n/2]==1){
			t[1][sum]++;
		}else{
            t[0][sum]++;
        }
		return;
	}
	dfs(k+1,sum);
	if(f[k-1]==1){
		return;
	}
	f[k]=1;
	dfs(k+1,(sum+a[k])%m);
	f[k]=0;
}
int ans;
void dfs2(int k,int sum){
	if(k>=n+1){
		if(f[n/2+1]==0){
			ans+=t[1][(m-sum)%m]; 
		}
		ans+=t[0][(m-sum)%m]; 
		return;
	}
	dfs2(k+1,sum);
    if(f[k-1]==1){ 
        return;
    }
	f[k]=1;
	dfs2(k+1,(sum+a[k])%m);
	f[k]=0;
}
signed main(){
	scanf("%lld%lld",&n,&m);
	for(int i=1;i<=n;i++){
		scanf("%lld",&a[i]);
	}
	dfs(1,0);
	dfs2(n/2+1,0);
	printf("%lld",ans);
	return 0;
} 
```

---

### 题解 18：题解：AT_abc427_f [ABC427F] Not Adjacent

- 作者：five_rice_water（UID 901471）
- 发布时间：2025-10-16 19:26
- 点赞：0
- 原文链接：https://www.luogu.com.cn/article/540lo2ay

折半搜索模板题。

因为 $n\le 60$，而选数的时候必须隔一个位置才能继续选，所以最终状态数大概略大于 $2^{30}$ 左右，加上折半搜索就是大于 $2^{16}$，但是肯定能过就是了。

关于折半搜索的原理，大概就是从起点和终点各搜索一半的状态，然后在中间计算，复杂度就从 $x^n$ 变成了 $x^{{\frac{n}{2}}+1}$。

注意 $n$ 的值是 $1$ 的时候要特判。

~~别问我怎么知道的，赛时被这件事情卡了好久结果赛后突然想明白了。~~

```c++
#include<bits/stdc++.h>
using namespace std;
#define int long long
const int N = 120;
int n,m,ans,cnt,a[N];
unordered_map<int,int>mp;
void dfs(int x,int sum,int limit,int flag){
    if(flag==1 && (x==n/2)){
        dfs(x+1,(sum+a[x])%m,limit,flag);
        return;
    }
    if(flag==100 && (x==n/2)){
        dfs(x+1,sum,limit,flag);
        return;
    }
    if(x>limit){
        sum%=m;
        if(limit==n/2) {
            mp[sum]++;
        }else{
            if(sum==0) ans+=mp[0];
            else ans += mp[m-sum];
        }
        return;
    }
    if(!(flag==1 && x==(n/2)-1))dfs(x+2,(sum+a[x])%m,limit,flag);
    dfs(x+1,sum,limit,flag);
}
void Main(){
    cin>>n>>m;
    for(int i = 1; i<=n; i++){
        cin>>a[i];
        a[i]%=m;
    }
    if(n==1){
        if(a[1]%m==0) cout<<2<<endl;
        else cout<<1<<endl;
        return;
    }
    dfs(1,0,n/2,1);
    dfs(n/2+2,0,n,0);
    mp.clear();
    dfs(1,0,n/2,100);
    dfs(n/2+1,0,n,0);
    cout<<ans<<"\n";
}
signed main(){
    ios::sync_with_stdio(0);
    cin.tie(0);cout.tie(0);
    int T = 1;
    while(T--){
        Main();
    }
    return 0;
}
```

---

### 题解 19：题解：AT_abc427_f [ABC427F] Not Adjacent

- 作者：anke2017（UID 1076971）
- 发布时间：2025-10-16 13:12
- 点赞：0
- 原文链接：https://www.luogu.com.cn/article/aw0kee8l

> 出不下去了，给你们写爆搜吧！

怎么还是暴力题，$n\le60$ 看着就很折半搜索。

看一下 $n\le30$ 的方案数，这题有很强的剪枝（相邻的数不能选），如果令剩下 $n$ 个数时的选择方案为 $f_n$，则

$$
f_n=f_{n-1}+f_{n-2},n\ge2
$$

其中，前一部分表示这个数不选，后一部分表示这个数选，则紧接着的一个数不选，只剩下 $n-2$ 个数。

这样，复杂度就很清楚了，是 $fib_{\frac{n}{2}-1}$ 级别的，$fib_{n}$ 表示第 $n$ 个斐波那契数，它是 $O({(\dfrac{1+\sqrt{5}}{2})}^{n})$ 的，或者说，$O(1.618^{n})$ 的。

复杂度（`unordered_map`）为 $O(1.618^{\frac{n}{2}})$，不高，可以通过。

注意 corner case：当你选择第一段的最后一个数的时候，你不能选择第二段的第一个数。

代码（常数较大）：
```cpp
#include<bits/stdc++.h>

using namespace std;
//#define int long long
int a[70];
unordered_map<int,int> mp,mp2;
int n,m;
int lst;
long long ans=0;
void dfs1(int now,int v)
{
	if(now==lst+1)
		mp[v]++;
	else if(now>lst+1)
		mp2[v]++;//选了第一段最后一个数
	else
		dfs1(now+1,v),dfs1(now+2,(v+a[now])%m);
}
void dfs2(int now,int v)
{
	if(now>lst)
		ans+=mp[(m-v)%m];
	else
		dfs2(now+1,v),dfs2(now+2,(v+a[now])%m);
}
void dfs3(int now,int v)
{
	if(now>lst)
		ans+=mp2[(m-v)%m];
	else
		dfs3(now+1,v),dfs3(now+2,(v+a[now])%m);
}
signed main()
{
	ios::sync_with_stdio(false);cin.tie(0);
	cin>>n>>m;
	for(int i=1;i<=n;i++)
	{
		cin>>a[i];
	}
	lst=n/2;
	dfs1(1,0);
	lst=n;
	dfs2((n/2)+1,0);
	dfs3((n/2)+2,0);//不能选第二段第一个数
	cout<<ans<<'\n';
	return 0;
}
/*
60 100
1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1
*/
```

---

### 题解 20：题解：AT_abc427_f [ABC427F] Not Adjacent

- 作者：abensyl（UID 641163）
- 发布时间：2025-10-16 12:47
- 点赞：0
- 原文链接：https://www.luogu.com.cn/article/r4pajq6u

首先，考虑一个朴素 dp，其中 $dp_{i,j,0}$ 表示考虑 $a$ 序列的前 $i$ 个数字，对 $M$ 取余为 $j$，没有选择 $a_i$ 的方案总数，$dp_{i,j,1}$ 表示考虑 $a$ 序列的前 $i$ 个数字，对 $M$ 取余为 $j$，选择了 $a_i$ 的方案总数。

转移简单，可以考虑贡献的思路：
- $dp_{i,\ (a_i+j\mod m),\ 1}=dp_{i-1,j,0}$，
- $dp_{i,j,0}=dp_{i-1,j,0}+dp_{i-1,j,1}$。

显然，这样做的时间复杂度和空间复杂度都是 $O(nM)$ 的，由于 $M$ 很大，所以不能通过此题，从时间和空间的角度都需要优化。

优化：首先观察数据范围，不难发现 $n\leq 60$ 是本题的突破口，可以考虑 meet in the middle 类似做法，对于前 $n\over 2$ 个数进行一次 dp，后 $n\over 2$ 个数字再进行一次 dp，最后把两次 dp 的结果汇总为答案，具体做法就是对于前一半余数为 $t$ 的情况，与后一半余数为 $(M-t)\mod M$ 的情况进行相乘贡献答案。

另外，显然余数的可能性远小于 $M$ 种，考虑使用 map 存储即可。

[代码 + AC 记录](https://atcoder.jp/contests/abc427/submissions/70132465)。

注意需要开 long long，另外需要一定程度的卡常。

---

