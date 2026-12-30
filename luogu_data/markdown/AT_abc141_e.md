# AT_abc141_e [ABC141E] Who Says a Pun?

- 难度：提高+/省选−（difficulty=4）
- 标签：动态规划 DP, 二分, 枚举, 哈希 hashing
- 提供者：洛谷
- 时间限制：2000 ms
- 内存限制：1048576 KB
- 题目链接：https://www.luogu.com.cn/problem/AT_abc141_e

## 题目描述

给定一个长度为 $N$ 的字符串 $S$。

请你求出所有作为 $S$ 的连续子串且在 $S$ 中不重叠地出现至少两次的非空字符串中，最长的长度是多少。

更严格地说，求满足以下条件的正整数 $len$ 的最大值：

- $l_1 + len \leq l_2$
- $S[l_1 + i] = S[l_2 + i]\ (i = 0, 1, \ldots, len - 1)$

存在整数 $l_1, l_2$（$1 \leq l_1, l_2 \leq N - len + 1$）使上述条件成立。若不存在这样的 $len$，请输出 $0$。

## 输入格式

输入以以下格式从标准输入读入。

> $N$ $S$

## 输出格式

输出作为 $S$ 的连续子串且在 $S$ 中不重叠地出现至少两次的非空字符串中，最长的长度。如果不存在这样的非空字符串，则输出 $0$。

## 样例

### 样例输入 #1

```text
5
ababa
```

### 样例输出 #1

```text
2
```

### 样例输入 #2

```text
2
xy
```

### 样例输出 #2

```text
0
```

### 样例输入 #3

```text
13
strangeorange
```

### 样例输出 #3

```text
5
```

## 提示

### 限制条件

- $2 \leq N \leq 5 \times 10^3$
- $|S| = N$
- $S$ 由小写英文字母组成

### 样例解释 1

满足条件的字符串有 `a`、`b`、`ab`、`ba`。这些字符串的最大长度为 $2$，因此答案为 $2$。注意，虽然 `aba` 作为 $S$ 的连续子串出现了两次，但无法取到满足 $l_1 + len \leq l_2$ 的 $l_1$ 和 $l_2$。

### 样例解释 2

不存在满足条件的非空字符串。

由 ChatGPT 4.1 翻译

## 题解（共 10 篇，已抓取 10 篇）

### 题解 1：AT5213 [ABC141E] Who Says a Pun?

- 作者：龙潜月十五（UID 223989）
- 发布时间：2021-04-09 17:31
- 点赞：9
- 原文链接：https://www.luogu.com.cn/article/w0kyigon

## 一、前言

看到题解都是二分 $+$ 哈希的做法，这里提供一种不同的思路——dp。

## 二、题意

给你一个字符串，找出两个 **互不重叠** 且 **完全相同** 的子串，求出它的最长长度。

## 三、思路

看到求两个完全相同的子串时，我们可以发现其与求 **最长公共子串** 相似，只不过是在同一个字符串中求。因此我们可以使用求最长公共子串类似的 dp 转移。设 $f_{i,j}$ 为以第 $i$ 个字符结尾的子串与以第 $j$ 个字符结尾的子串的公共子串长度，当 $s_i=s_j$ 时，$f_{i,j}=f_{i-1,j-1} + 1$。

但还需要注意，两个子串 **互不重叠**，因此需要满足 $f_{i-1,j-1} \leq j - i-1$ 才能转移。

## 四、代码

```cpp
#include <bits/stdc++.h>
using namespace std;
typedef long long ll;

inline ll read() {
    ll sum = 0, ff = 1;
    char ch = getchar();
    while(ch < '0' || ch > '9') {
        if(ch == '-') {
            ff = -1;
        }
        ch = getchar();
    }
    while(ch >= '0' && ch <= '9') {
    	sum = sum * 10 + ch - 48;
        ch = getchar();
    }
    return sum * ff;
}

const int N = 5e3 + 7;
int n, f[N][N], maxn;
char s[N];

int main() {
	n = read();
	for(int i = 1; i <= n; i++)
		cin >> s[i];
	
	for(int i = 1; i <= n - 1; i++)
		for(int j = i + 1; j <= n; j++)
			if(s[i] == s[j] && f[i - 1][j - 1] <= j - i - 1)
				f[i][j] = f[i - 1][j - 1] + 1, maxn = max(maxn, f[i][j]);
	
	printf("%d\n", maxn);
    return 0;
}

```

---

### 题解 2：[ABC141E] Who Says a Pun? 题解

- 作者：CuteSheep128（UID 553501）
- 发布时间：2025-01-21 14:38
- 点赞：3
- 原文链接：https://www.luogu.com.cn/article/5tewo1tt

主播主播，DP 确实很好写，但是还是太复杂了，有没有更好写的做法？

有的有的，像这样的做法还有 $n$ 个。

提供一种题解没有的做法。

考虑枚举每个子串的开头的距离 $i$。

记录一个 $cnt$ 表示目前从这个位置开始的后缀大小

扫一遍比较 $s_j,s_{j+i}$ 的关系，相同 $cnt$ 加一个，否则清零。

由于答案要求不交，我们每次对 $i$ 取 $\min$。

最后代码非常非常短。


```cpp
#include <bits/stdc++.h>
using namespace std;
int n,ans=0;
string str;
int main(){
    cin>>n;
    cin>>str;
    for(int i=1;i<=n;i++){
        int cnt=0;
        for(int j=0;j<n-i;j++){
            if(str[j]==str[j+i])cnt++;
            else cnt=0;
            ans=max(ans,min(cnt,i));
        }
    }
    cout<<ans<<"\n";
    return 0;
}
```

---

### 题解 3：ABC141E Who Says a Pun

- 作者：_Life_（UID 87434）
- 发布时间：2021-03-18 09:05
- 点赞：3
- 原文链接：https://www.luogu.com.cn/article/e8dntr7o

### 题意

给你一个字符串，请找到两个最长的互相不重叠且完全相同的子串，并输出它的长度。

### 题解

二分最长子串的长度 `check()`用滚动字符串哈希+`map`写 时间复杂度 $O(n\log^2 n)$

事实上本题还有其他的一些坑点 ~~我已经帮你把雷踩完了~~：
1. 判断字符串是否重叠的时候不要写挂 写挂了的话试试这组hack数据
```
Input:
4
aaaa
Output:
2
```
2. 小心哈希碰撞 以`1919`为`base`是我在校内OJ交了十来发才试出来的 你也可以通过双哈希或暴力判串之类的技巧避免 ~~我懒所以没写~~

### 代码
```cpp
#include<map>
#include<cstdio>
#define int long long
#define mod 1000000007
#define base 1919//小心哈希碰撞！
int n,hash[5050];
char str[5050];
int pow(int a,int b)
{
	if(b==0)
		return 1;
	if(b==1)
		return a;
	int ans=pow(a,b/2);
	ans=ans*ans%mod;
	if(b&1)
		ans=ans*a%mod;
	return ans;
}
int check(int m)
{
	std::map <int,int> mp;
	int k=pow(base,m);
	for(int i=1;i<=n;i++)
	{
		if(i+m-1>n)
			break;
		int t=(hash[i+m-1]-hash[i-1]*k%mod+mod)%mod;
		if(mp.find(t)!=mp.end())//我就是这里判字符串是否重叠写锅了
		{
			if(mp[t]+m-1<i)
				return 1;
		}
		else
			mp[t]=i;
	}
	return 0;
}
signed main()
{
	std::scanf("%lld %s",&n,str+1);
	for(int i=1;i<=n;i++)
	 	str[i]=str[i]-'a';
	for(int i=1;i<=n;i++)
		hash[i]=(hash[i-1]*base+str[i])%mod;
	int l=1,r=n,ans=0;
	while(l<=r)
	{
		int m=(l+r)/2;
		if(check(m))
			ans=m,l=m+1;
		else
			r=m-1;
	}
	std::printf("%lld",ans);
}
```

---

### 题解 4：[ABC141E] Who Says a Pun? 题解

- 作者：cppcppcpp3（UID 722253）
- 发布时间：2023-03-24 19:13
- 点赞：2
- 原文链接：https://www.luogu.com.cn/article/5qjl2778

### Problem
给出一个长度为 $n$（$1 \le n \le 5 \times 10^3$）的字符串，请找到两个互相不重叠且完全相同的子串，并输出它的最大长度。

### Solution

答案满足单调性：令 $i<j$，若 $j$ 满足条件，则我们在长度为 $j$ 的两个不重叠相同子串中截取长度为 $i$ 的一段即可。

考虑二分。

字符串相同可以用哈希解决。在 check 函数中，枚举长度为 $mid$ 的子串，在 map 中存储其最左边与其哈希值相同子串的右端点。如果当前子串左端点大于 map 值，说明已经找到一对互不重叠并完全相同的子串。

### Code
```cpp
#include<bits/stdc++.h>
#define il inline
#define int long long
using namespace std;
const int N=2e5+5;
const int B=131;
const int P=998244353; //哈希模数。

il int wrd(){
	int x=0,f=1; char c=getchar();
	while(!isdigit(c)){if(c=='-')f=-1;c=getchar();}
	while(isdigit(c)) x=x*10+c-48,c=getchar();
	return x*f;
}

int n,ans,pw[N],h[N];
string s;
map<int,int> mp; //记录上一个同样的字符串的右端点。 

il void init(){
	pw[0]=1;
	for(int i=1;i<=n;++i){
		pw[i]=pw[i-1]*B%P;
		h[i]=(h[i-1]*B+(int)s[i])%P;
	}
}

int Hash(int l,int r){
	return (h[r]-h[l-1]*pw[r-l+1]%P+P)%P; 
}

bool check(int x){
	mp.clear(),mp[Hash(1,x)]=x;
	for(int i=2;i+x-1<=n;++i){
		int j=i+x-1,v=Hash(i,j);
		if(!mp[v]) mp[v]=j;
		else if(mp[v]<i) return 1;
	}
	return 0;
}

main(){
	n=wrd(),cin >> s,s=" "+s;
	init();
	int l=0,r=n;
	while(l<=r){
		int mid=(l+r)>>1;
		if(check(mid)) ans=mid,l=mid+1;
		else r=mid-1;
	}
	return printf("%lld",ans),0;
}
```

---

### 题解 5：题解：AT_abc141_e

- 作者：gaozeju（UID 800163）
- 发布时间：2026-05-05 11:13
- 点赞：1
- 原文链接：https://www.luogu.com.cn/article/fjra7my5

### 前言
大炮打蚊子
### 正文
看到子串想到 SAM，然后对于 SAM 的每个节点统计答案。我们预处理出节点 $i$ 的 endpos 集合的最大值 $bac_i$ 和最小值 $fro_i$，答案即为 $\max_{i=1}^{cnt}\min(len_i,bac_i-fro_i)$，时间复杂度 $O(n)$。
### 代码
大多是板子，没什么好说的。
```cpp
#include<bits/stdc++.h>
using namespace std;
const int N = 5e5+7;
int n, ans;
string s;
int rk[N<<1];
struct SAM{
	struct unit{
		int son[26];
		int len, link;
	}u[N<<1];
	int fro[N], bac[N];
	int cnt, lst;
	SAM(){
		u[0].link = -1;
	}
	void insert(char c){
		int x = ++cnt;
		u[x].len = u[lst].len+1;
		int p = lst;
		lst = x;
		while(p != -1 && !u[p].son[c-'a']){
			u[p].son[c-'a'] = x;
			p = u[p].link;
		}
		if(p == -1) return ;
		int q = u[p].son[c-'a'];
		if(u[q].len == u[p].len+1) return (void)(u[x].link = q);
		int y = ++cnt;
		u[y] = u[q];
		u[y].len = u[p].len+1;
		while(p != -1 && u[p].son[c-'a'] == q){
			u[p].son[c-'a'] = y;
			p = u[p].link;
		}
		u[q].link = u[x].link = y;
	}
	void core(){
		int x = 0;
		for(int i = 0; i < n; i++){
			x = u[x].son[s[i]-'a'];
			rk[i+1] = x;
		}
		for(int i = 1; i <= n; i++){
			x = rk[i];
			while(x != -1 && !fro[x]){
				fro[x] = i;
				x = u[x].link;
			}
		}
		for(int i = n; i >= 1; i--){
			x = rk[i];
			while(x != -1 && !bac[x]){
				bac[x] = i;
				x = u[x].link;
			}
		}
		for(int i = 1; i <= cnt; i++) ans = max(ans, min(u[i].len, bac[i]-fro[i]));
	}
}as;
int main(){
	ios::sync_with_stdio(0);
	cin.tie(0);
	cin >> n;
	cin >> s;
	for(int i = 0; i < n; i++) as.insert(s[i]);
	as.core();
	cout << ans;
	return 0;
}

```

---

### 题解 6：AT_abc141_e 题解

- 作者：_Flame_（UID 542309）
- 发布时间：2023-03-24 14:47
- 点赞：0
- 原文链接：https://www.luogu.com.cn/article/zvez6vvu

## 思路

看到数据范围可以过 $O(n^2)$，想到可以使用 dp。

思路和最长公共子串比较相似。设一个二维状态 $f_{i,j}$ 表示以 $a_i$ 与 $a_j$ 为结尾的最长公共子串的长度，则当 $a_i=a_j$ 时,有状态转移如下：

$$ dp_{i,j}=dp_{i-1,j-1}+1$$

然后看到题目中有一个限制，就是两个字串不能互相重叠，这个问题可以通过一个特判解决，当 $dp_{i-1,j-1}\le j-i-1$ 时，即在加上当前的位置之前，最长公共子串长度小于两数之间的距离方可进行转移。

## Code

```cpp

#include<bits/stdc++.h>
#define int long long
using namespace std;

static char buf[1000000],*p1=buf,*p2=buf;

inline int read(){
	char c=getchar();
	int res=0,f=1;
	while(c<'0'||c>'9'){
		if(c=='-')f=-1;
		c=getchar();
	}
	while(c>='0'&&c<='9'){
		res=res*10+c-'0';
		c=getchar();
	}
	return res*f;
}

inline void write(int x){
	static char buf[20];
	static int len=-1;
	if(x<0){
		putchar('-');
		x=-x;
	}
	do{
		buf[++len]=x%10;
		x/=10;
	}
	while(x);
	while(len>=0){
		putchar(buf[len--]+48);
	}
}

const int maxn=5010;
//const int maxm=1e10;
const int mod=1e9+7;
const int inf=1e18;

int n;
int ans=-inf;
string s;

int dp[maxn][maxn];

void init(){
	dp[1][1]=0;
	s=" "+s;
}

int len(int l,int r){
	return r-l-1;
}

void solve(){
	n=read();
	cin>>s;
	init();
	for(int i=1;i<=n-1;i++){
		for(int j=i+1;j<=n;j++){
			if(s[i]==s[j]&&dp[i-1][j-1]<=len(i,j)){
				dp[i][j]=dp[i-1][j-1]+1;
			}
		}
	}
	for(int i=1;i<=n;i++){
		for(int j=1;j<=n;j++){
			ans=max(ans,dp[i][j]);
		}
	}
	write(ans);
	puts("");
	return ;
}

signed main(){
	int T=1;
	while(T--){
		solve();
	}
	return 0;
}

```

---

### 题解 7：AT_abc141_e 题解

- 作者：gdf_yhm（UID 754153）
- 发布时间：2023-03-24 14:45
- 点赞：0
- 原文链接：https://www.luogu.com.cn/article/eqpalthl

[AT_abc141_e](https://www.luogu.com.cn/problem/AT_abc141_e)

[Who Says a Pun?](https://atcoder.jp/contests/abc141/tasks/abc141_e)

### 思路

设 $ans$ 为最终答案。对于长度 $i$，$i\leq ans$ 时，$i$ 一定符合条件；反之一定不符合条件。所以二分答案。答案区间是 $[1,\lfloor \frac {n}{2} \rfloor]$，复杂度 $O(\log n)$。


要 $O(n \log n)$ 内验证。

hash 加上 map。

hash 可以在 $O(n)$ 预处理，$O(1)$ 算出每一段字符的一个特征值。设 hash 数组 $hsh_i$，$mod$ 为选取的模数。

$$hsh_i=(hsh_{i-1}\times base+c_i)\bmod mod$$

其中，$l$ 到 $r$ 的特征值
$$calc(l,r)=(hsh_r-hsh_{l-1}\times pw_{r-l+1}\bmod mod+mod)\bmod mod$$

如果 $calc(x,y)=calc(xx,yy)$ 且 $y+1\leq xx$，则说明两段相等。

我选的 $base=31$，$mod=10^9 +7$，并没有 hash 冲突，一次过了。

再用 map 记录之前的区间特征值，判断即可。扫一遍 $O(n)$，map 是 $O(\log n)$，总复杂度 $O(n\log ^2 n)$。

### code

```cpp
#include<bits/stdc++.h>
#define int long long
using namespace std;
const int maxn=5010;
const int inf=1e18;

int n;
char c[maxn];
int hsh[maxn],base=31,mod=1000000007,pw[maxn];
map<int,int> mp;
int cnt;
int l,r,mid,ans;

int calc(int l,int r){
	return (hsh[r]-hsh[l-1]*pw[r-l+1]%mod+mod)%mod;
}

bool check(int x){
	int now,lst;
	mp.clear();cnt=0;
	for(int i=n-x;i>=x;i--){//枚举前面一个区间的结尾处
		now=calc(i-x+1,i);lst=calc(i+1,i+x);
//		cout<<i<<" "<<x<<" "<<now<<" "<<lst<<"\n";
		mp[lst]=++cnt;
		if(mp[now])return true;
	}
	return false;
}

signed main(){
	cin>>n>>c+1;pw[0]=1;
	for(int i=1;i<=n;i++)pw[i]=pw[i-1]*base%mod;
	for(int i=1;i<=n;i++)hsh[i]=(hsh[i-1]*base+(c[i]-'a'+1))%mod;
	l=1,r=n>>1;
	while(l<=r){
		mid=l+r>>1;
		if(check(mid)){
			l=mid+1;
			ans=mid;
		}
		else r=mid-1;
	}
	printf("%d\n",ans);
}

```

---

### 题解 8：AT5213 [ABC141E] Who Says a Pun? 题解

- 作者：让风忽悠你（UID 224926）
- 发布时间：2022-03-11 22:48
- 点赞：0
- 原文链接：https://www.luogu.com.cn/article/sbg0l1r3

实际上是个最长公共子段。

因为数据范围比较小所以可以直接考虑 $O(n^2)$ 做法，但是要求所选择子串没有重叠部分，所以要注意当前判断的两个点的距离。

```cpp
#include<cstdio>
#include<algorithm>
#include<cstring>
#include<iostream>
#define N 5005

using namespace std;

int n,ans;
char a[N];
int dp[N][N];

int main(){
	scanf("%d",&n);
	scanf(" %s",a+1);
	for(int i=1;i<=n;i++)
		for(int j=i+1;j<=n;j++)
			if(a[i]==a[j] && j-i-1>=dp[i-1][j-1])
			// j-i-1 是因为当前在判断新的一个字符，所以子串长度会 +1 
				dp[i][j]=dp[i-1][j-1]+1,ans=max(ans,dp[i][j]);
	// 普通的最长公共子段 
	printf("%d",ans);
	return 0;
}
```

---

### 题解 9：AT5213 [ABC141E] Who Says a Pun? 题解

- 作者：Acerkaio（UID 514850）
- 发布时间：2022-02-28 17:16
- 点赞：0
- 原文链接：https://www.luogu.com.cn/article/5f189tzq

哎，dalao 们都写二分和哈希，我都不会啊~
## 思路：
动态规划。  
看到此题其实也不是没啥想法。想了一下，是“最长公共连续子序列问题”。  
设 $f_{i,j}$ 为已 $a_i$ 结尾与已 $b_j$ 结尾的最长公共连续子序列。    
由于是“连续”的，所以易得：当 $a_i = b_j$ 时 $f_{i,j}=f_{i-1,j-1}+1$。  
又由于两个串互相不重叠，所以只需要 $a_i$ 一个串进入动态规划就好了，判断过程中还需判断 $f_{i-1,j-1} < i-j$ 因为当 $f_{i-1,j-1} \ge i-j$时就重合了（这一区间的连续子序列都比这一区间大了，肯定重合了呀，自己想想吧，$f_{i,j}$ 为已 $a_i$ **结尾**与已 $b_j$ **结尾**的最长公共连续子序列）。

## CODE：
```cpp
#include<iostream>
using namespace std;
const int N=5001;
char a[N];
int n;
int f[N][N],maxn=0;
int main(){
  cin>>n;
  cin>>a+1;
  for(int i=1;i<=n-1;i++)
    {
      for(int j=i+1;j<=n;j++)
	    {
	      if(a[i]==a[j]&&f[i-1][j-1]<j-i)
	       f[i][j]=f[i-1][j-1]+1;
	      maxn=max(f[i][j],maxn);
    	}
    }
  cout<<maxn<<'\n';
  return 0;
}

```

---

### 题解 10：AT5213 [ABC141E]

- 作者：极寒神冰（UID 115779）
- 发布时间：2021-03-25 08:07
- 点赞：0
- 原文链接：https://www.luogu.com.cn/article/okhrgzip

二分目标串的长度$|S|$，将$h$数组划分成若干个$LCP\ge|S|$的段，利用$RMQ$对每个段求其中出现的数最大和最小的下标，若这两个下标的距离满足条件，则一定有长度为$|S|$的字符串不重叠地出现了两次。即找到所有满足$\min(height[i])\ge mid (l\leq i\leq r)$的区间，若$\max(sa[i])-\min(sa[i])\ge mid$则答案可行。

```
bool check(int x)
{
    int mx=-1,mn=inf;
    R(i,1,n) 
    {
        if(ht[i]<x) mx=sa[i],mn=sa[i];
        else
        {
            ckmax(mx,max(sa[i],sa[i-1]));
            ckmin(mn,min(sa[i],sa[i-1]));
            if(mx>=x+mn) return 1; 
        }
    }
    return 0;
}
signed main()
{
    n=read();
    scanf("%s",s+1);
    s[++n]='#';
    get_SA(s,sa,rk,n,ht);
    int l=1,r=n,best=0;
    while(l<=r) 
    {
        int mid=(l+r)>>1;
        if(check(mid)) best=mid,l=mid+1;
        else r=mid-1;
    }
    writeln(best);
}
```

---

