# AT_abc471_f [ABC471F] Concat (maximize)

- 难度：提高+/省选−（difficulty=5）
- 标签：字符串, 贪心, 排序
- 提供者：洛谷
- 时间限制：2000 ms
- 内存限制：1048576 KB
- 题目链接：https://www.luogu.com.cn/problem/AT_abc471_f

## 题目描述

给定 $N$ 个仅由数字组成的字符串 $S_1, S_2, \dots, S_N$。

请从中恰好选择 $K$ 个字符串，按任意顺序拼接，将拼接后的字符串（去除前导零后）视为十进制整数，求这个整数的最大值。

特别地，若拼接后的字符串全部由 `0` 组成，则其值为 $0$。

## 输入格式

输入第一行包含两个整数 $N, K$。

接下来 $N$ 行，每行一个字符串 $S_i$。

## 输出格式

输出一行一个整数，表示答案。

## 样例

### 样例输入 #1

```text
3 2
123
45
6
```

### 样例输出 #1

```text
45123
```

### 样例输入 #2

```text
5 3
00000
00
1
0000
000
```

### 样例输出 #2

```text
1000000000
```

### 样例输入 #3

```text
9 9
0000000001
000000002
00000003
0000004
000005
00006
0007
008
09
```

### 样例输出 #3

```text
90080007000060000050000004000000030000000020000000001
```

## 提示

**【样例 1 解释】**

从 `123`、`45`、`6` 中选择 $2$ 个拼接，可能得到 `12345`、`1236`、`45123`、`456`、`6123`、`645` 共 $6$ 种结果。

将它们视为整数后的最大值是 $45123$。

**【样例 3 解释】**

注意答案需要去除前导零后输出。

**【数据范围】**

- $1 \le K \le N \le 10^5$；
- $1 \le |S_i| \le 10$；
- $S_i$ 仅包含数字字符 `0` 到 `9`。

## 题解（共 7 篇，已抓取 7 篇）

### 题解 1：题解：AT_abc471_f [ABC471F] Concat (maximize)

- 作者：Grammar_hbw（UID 856004）
- 发布时间：2026-08-15 22:31
- 点赞：9
- 原文链接：https://www.luogu.com.cn/article/pf8rnmd2

首先考虑已经选出 $k$ 个串之后怎么做。

结论：定义 $+$ 表示字符串的连接，$>$ 为字典序的比较，则当 $s+t>t+s$ 时 $s$ 应该排在 $t$ 前面，记为 $s >> t$。

证明：如果 $s$ 与 $t$ 相邻，$s$ 在 $t$ 前，$t>>s$，那由 $>>$ 的定义，交换 $t$ 和 $s$ 一定不劣。

我们注意到 $>>$ 是一种全序关系。也就是说我们可以直接按 $>>$ 排序，因为这个关系不存在环。代码中定义为 cmp 类。

全序关系的证明：显然自己不 $>>$ 自己。显然如果 $a>>b$ 那没有 $b>>a$。对于三个串 $a,b,c$，我们有 $a>>b$ 等价于 $n(a)×10^{|b|}+b>n(b)×10^{|a|}+a$，其中 $n(x)$表示字符串 $x$ 对应的十进制，$|x|$ 表示 $x$ 的长度。整理一下得到 $\dfrac{n(a)}{10^{|a|}-1}>\dfrac{n(b)}{10^{|b|}-1}$，显然两边变成单元函数了。（此时分母肯定非 $0$。）实数比较的传递性显然，那我们也证明了 $>>$ 关系的传递性，综上 $>>$ 关系没有环。

考虑如何选 $k$ 个串。显然第一个串必须是同长度中最大的串，枚举之。容易发现剩下 $(k-1)$ 个串的长度一定要最大，长度相同看字典序。我无法证明第一个串全 $0$ 时这种方法的正确性，但如果存在不是全 $0$ 的串那第一个串全 $0$ 一定不优，否则答案为 $0$，因此这个正确性不重要。枚举长度之后选剩下的串，按 $>>$ 排序，然后作比较即可。

:::info[Code Time]
```
#include <bits/stdc++.h>
using namespace std;
struct hbw{ // 答案串的比较。
	bool operator()(const string& s,const string& t)const{
		if(s.length()!=t.length()) return s.length()<t.length();
		return s<t;
	}
};
struct cmp{bool operator()(const string& s,const string& t)const{return s+t>t+s;}}; // >>。
vector<string> a[11];
int main(){
	cin.tie(0)->sync_with_stdio(0);
	int n,k;
	cin>>n>>k;
	string s;
	for(int i=1;i<=n;i++){
		cin>>s;
		a[s.length()].push_back(s);
	}
	for(int i=1;i<=10;i++) sort(a[i].begin(),a[i].end(),greater<string>());
	string ans="";
	for(int i=1;i<=10;i++){
		if(a[i].empty()) continue;
		string tmp=a[i][0],qwq;
		vector<string> awa;
		int cnt=k-1;
		for(int j=10;j;j--){
			int v=a[j].size();
			for(int x=(j==i);x<v&&cnt;x++) awa.push_back(a[j][x]),cnt--;
		}
		sort(awa.begin(),awa.end(),cmp());
		for(auto& j:awa) tmp+=j;
		bool flg=0;
		for(auto j:tmp){
			if(j!='0') flg=1;
			if(flg) qwq+=j;
		} //一定要最后再去前导零。
		ans=max(ans,qwq,hbw());
	}
	if(ans.empty()) ans="0"; // 特判空串。
	cout<<ans<<'\n';
	return 0;
}
```

---

### 题解 2：题解：AT_abc471_f [ABC471F] Concat (maximize)

- 作者：Big_Cake_awa（UID 1529225）
- 发布时间：2026-08-16 10:27
- 点赞：3
- 原文链接：https://www.luogu.com.cn/article/iszyzurq

小店解析：Fast IO 错了。

下面 $\overline{ab}$ 表示字符串 $a,b$ 经过拼接后的结果。

首先有一个贪心：字符串越长一定更优，于是考虑将字符串先按长度降序排序。

做过 P1012 的应该都觉得熟悉。那题有一个结论：若字符串 $x$ 与 $y$ 比较谁先排前面，看 $\overline{xy}$ 和 $\overline{yx}$ 谁大即可。于是在前 $k$ 个字符串按照此类方法排序后拼接输出。

but 由于开头受前导 $0$ 的印象，这个可能并不是最优的。于是我们在后面 $n-k$ 个字符串中选出数最大的，放到开头，然后在前 $k-1$ 个字符串按照前面的排序方法，按顺序拼接。

答案就是这两种方法取大值。

:::success[AC code]
```cpp
const int N=1e5+8;
int n,k;
string s[N];
string a[N],b[N];
string my_max(string x,string y) {
	if(x.size()!=y.size()) 
		return x.size()>y.size()?x:y;
	return x>y?x:y;
}
signed main()
{
	cin>>n>>k;
	rep(i,1,n) cin>>s[i];
	sort(s+1,s+n+1,[](string x,string y) {if(x.size()==y.size()) return x>y;return x.size()>y.size();});
	
	rep(i,1,k) a[i]=s[i];
	sort(a+1,a+k+1,[](string x,string y) {return x+y>y+x;});
	string ans="";
	rep(i,1,k) ans+=a[i];
	ans.erase(0,ans.find_first_not_of("0"));
	if(ans=="") ans="0";
	
	string qwq="";
	rep(i,k+1,n) {
		s[i].erase(0,s[i].find_first_not_of("0"));
		qwq=my_max(qwq,s[i]);
	}
	rep(i,1,k) b[i]=s[i];
	sort(b+1,b+k,[](string x,string y) {return x+y>y+x;});
	rep(i,1,k-1) qwq+=b[i];
	qwq.erase(0,qwq.find_first_not_of("0"));
	if(qwq=="") qwq="0";
	cout<<(my_max(qwq,ans));
	return 0;
}
```
:::

---

### 题解 3：题解：AT_abc471_f [ABC471F] Concat (maximize)

- 作者：Black_Squash（UID 1779584）
- 发布时间：2026-08-16 09:21
- 点赞：3
- 原文链接：https://www.luogu.com.cn/article/si2neubf

F 数据最水的一集，赛时过 F 最少的一集，after contest 最多的一集。

# 思路

首先看到拼数可以自然而然地想到 [P1012 [NOIP 1998 提高组] 拼数](https://www.luogu.com.cn/problem/P1012)，根据这题的结论我们可以在选出 $k$ 个数地情况下轻松算出最大的数。

但是发现这题很坑，最大的问题在于前导零：

- 前导零可以算长度，放在中间可以增加结果长度。
- 前导零不算大小，放在开头完全没用。

所以不能只做一次贪心，得想想办法。不过赛时的数据说不定能水过去。

---

假设我们已经确定了字符串 $S_x$ 第一个出现，那么剩余的 $k-1$ 个字符串得到的答案 $T$ 显然满足 $\mathrm{INT}(S_x+T)=\mathrm{INT}(S_x) \times 10^{|T|}+\mathrm{INT}(T)$。

因此在 $S_x$ 固定的情况下，考虑先最大化 $|T|$，然后最大化 $\mathrm{INT}(T)$。所以可以想到排序规则：以 $|S_i|$ 为第一关键字，以 $\mathrm{INT}(S_i)$ 为第二关键字从大到小进行排序。

接下来考虑 $S_x$：

- 当 $x \leq k$ 时，选择 $S_1,S_2,\cdots,S_k$。
- 当 $x>k$ 时，除了 $S_x$ 以外的 $k-1$ 个字符串应该为 $S_1,S_2,\cdots,S_{k-1}$。显然在这种情况下，选择 $\mathrm{INT}(S_x)$ 较大的 $x$ 是最优的。

两种方法取最大值就行了。

# 代码实现

:::success[AC Code]

```cpp
#include<bits/stdc++.h>
using namespace std;
typedef long long ll;
const int N=1e5+5;
int n,k;
vector<string>s1,s2;
struct node
{
	string s;
	ll x;	
}a[N]; 
string del(string s)
{
	int pos=0;
	while(s[pos]=='0'&&pos+1<s.size())pos++;
	return s.substr(pos);
}
ll cal(string s)
{
	ll res=0;
	for(int i=0;i<s.size();i++)
        res=res*10+(s[i]-'0');
	return res;
}
bool cmp1(const node& x,const node& y)
{
	if(x.s.size()!=y.s.size())return x.s.size()>y.s.size();
	return x.x>y.x; 
}
bool cmp2(const string& x,const string& y)
{
	return x+y>y+x;
}
int main()
{
	ios::sync_with_stdio(false);
	cin.tie(0);cout.tie(0);
	cin>>n>>k;
	for(int i=1;i<=n;i++)
	{
		cin>>a[i].s;
		a[i].x=cal(del(a[i].s));
	}
	sort(a+1,a+n+1,cmp1);
	for(int i=1;i<=k;i++)s1.push_back(a[i].s);
	for(int i=1;i<k;i++)s2.push_back(a[i].s);
	int maxid=0;
	for(int i=k;i<=n;i++)
		if(a[i].x>a[maxid].x)
			maxid=i;
	s2.push_back(a[maxid].s);
	sort(s1.begin(),s1.end(),cmp2);
	sort(s2.begin(),s2.end(),cmp2);
	string ans1="",ans2="";
	for(string s:s1)ans1+=s;
	for(string s:s2)ans2+=s;
	ans1=del(ans1),ans2=del(ans2);
	if(ans1.size()!=ans2.size())
	{
		if(ans1.size()>ans2.size())cout<<ans1<<'\n';
		else	cout<<ans2<<'\n'; 
	}
	else
	{
		if(ans1>ans2)cout<<ans1<<'\n';
		else	cout<<ans2<<'\n';
	}
	return 0;
}
```
:::

---

### 题解 4：题解：AT_abc471_f [ABC471F] Concat (maximize)

- 作者：C202301（UID 975726）
- 发布时间：2026-08-16 11:55
- 点赞：4
- 原文链接：https://www.luogu.com.cn/article/yxmm0elo

拼数加强版。注：题解不会讲拼数结论的证明，想看自行去 P1012。

考虑下怎么扩展。发现主要有两个区别：

- 我们需要选数。
- 有前导 $$0$$。

先考虑怎么选。显然不是按照拼数方法排序取前 $K$ 个，为什么呢，因为前 $K$ 个长度可能不是很大。那么这启发我们按照长度先排序。

同一长度怎么排呢，思考我们希望说假设忽略前导 $0$ 这个事实下我们选 $K$ 个就是最优的，那么我们肯定是把字典序大的往前。为啥呢，同一长度下字典序大肯定大，调整法容易证明最优。

好排完了，我们第一种方案就是选前 $K$ 个对吧，选出前 $K$ 个我们发现可以直接按拼数方法做，去个前导 $0$ 即可，为啥呢，发现我们的排序方法 $S+T >T+S$（此处为字符串排序）自然的就会为我们选择一个前导 $0$ 最少的放开头。因此该方法仍然是最优的。

好了上述做法有啥漏洞呢，发现说诶大事不妙如果长度很长的那些全都是一长串 $0$ 怎么办呢，我们发现我们只需要处理一下放的第一个数，那假设不放前 $K$ 个，什么放开头呢，显然是 $[K+1,N]$ 中看作数值（取掉前导 $0$）最大的数。调整法可证明最优。

然后剩下的按照字典序排序，两个方案取个 $\max$ 既可。如果实现不佳注意特判全 $0$ 和 $n=k$ 两个部分。

::::info[实现]
```cpp
#include<bits/stdc++.h>
using namespace std;
constexpr int N = 1e5;
struct Node {
  string s, t;
  bool operator < (const Node cpr) const {
    if(s.size() != cpr.s.size()) return s.size() > cpr.s.size();
    if(t.size() != cpr.t.size()) return t.size() > cpr.t.size();
    return t > cpr.t;
  }
}nd[N + 5];
bool cmp(string x, string y) {return x + y > y + x; }
bool cmp2(Node x, Node y) {
  if(x.t.size() != y.t.size()) return x.t.size() > y.t.size();
  return x.t > y.t;
}
string Acc(string tt) {
  string str = "";
  bool flag = 0;
    for(auto x : tt) if(!flag && x == '0') continue; else str += x, flag = 1;
  return str;
}
int main() {
  int n, k; cin >> n >> k;
  bool flag = 0;
  for(int i = 1; i <= n; ++i) {
    cin >> nd[i].s;
    nd[i].t = Acc(nd[i].s);
    for(auto x : nd[i].s) if(x != '0') flag = 1;
  }
  if(!flag) {cout << 0; return 0;}
  if(n == k) {
    vector<string> rr;
    string Ans = "";
    for(int i = 1; i <= n; ++i) rr.push_back(nd[i].s);
    sort(rr.begin(), rr.end(), cmp); for(auto x : rr) Ans += x;
    cout << Acc(Ans); return 0;
  }
  sort(nd + 1, nd + n + 1);
  vector<string> rr;
  for(int i = 1; i <= k; ++i) rr.push_back(nd[i].s);
  sort(rr.begin(), rr.end(), cmp);
  string Ans = "", Po = ""; for(auto x : rr) Ans += x;
  Ans = Acc(Ans); rr.clear();  
  for(int i = 1; i < k; ++i) rr.push_back(nd[i].s);
  sort(nd + k + 1, nd + n + 1, cmp2);
  sort(rr.begin(), rr.end(), cmp); for(auto x : rr) Po += x;
  Po = nd[k + 1].t + Po; Po = Acc(Po);
  cout << (Po.size() == Ans.size() && Po < Ans || Po.size() < Ans.size() ? Ans : Po);
  return 0;
}
```
::::

---

### 题解 5：题解：AT_abc471_f [ABC471F] Concat (maximize)

- 作者：_Fireflies_（UID 918478）
- 发布时间：2026-08-16 09:56
- 点赞：3
- 原文链接：https://www.luogu.com.cn/article/wogw7bou

ABCDEF，$\color{gold}\text{perf 2058},\color{green} +196$。

我竟然能开出 F？！！

## 思路：

拿到这个题一眼想到[拼数](https://www.luogu.com.cn/problem/P1012)，但是这题相比之下多了一个前导 $0$ 的存在，考虑怎么处理前导 $0$。

先按长度为第一关键词，字典序为第二关键词选出 $k$ 个最大的。

首先只要有一个没有前导 $0$ 的，只需特判排序出的前 $k$ 个字符串，如果选的全都带有前导 $0$，则将枚举别的字符串，看是否要把当前最差的一个换成一个无前导 $0$ 的字符串，这样我们就选出了 $k$ 个字符串，再按照拼数的方法排序一遍并输出即可。

如果全部字符串都有前导 $0$，我们考虑枚举组成答案的第一个字符串，所以我们只关心第一个含非 $0$ 字符的字符串的大小。

要枚举的东西只有长度、第一个非 $0$ 字符的位置，是否处在前 $k$ 个中，这样的复杂度仅仅是 $O(l^2)$，完全可以接受。

固定这个枚举的串在第一位，其余的再按拼数的方法排序后拼在后面即可。

特判全部串都是 $0$ 组成的情况输出 $0$。

复杂度 $O(n \log n + l^2n)$。

::::success[代码]
```cpp
#include <bits/stdc++.h>
using namespace std;
//#define int ll
//#define ll long long
#define pb emplace_back
#define pr pair<int,int>
#define mp make_pair
#define endl "\n"
inline int read(){int x=0,f=1;char ch=getchar();while(ch<'0'||ch>'9'){if(ch=='-')f=-1;ch=getchar();}while(ch>='0'&&ch<='9'){x=x*10+ch-48;ch=getchar();}return x*f;}
void write(int x){if(x<0)putchar('-'),x=-x;if(x<10)putchar(x+'0');else write(x/10),putchar(x%10+'0');}
int ksm(int a,int b,int c){int r=1;a%=c;r%=c;while(b){if(b&1){r*=a;r%=c;}r%=c;a*=a;a%=c;b>>=1;}return r;}

struct node{
	string s;
	int l,z,id;
};
bool cmp1(node a,node b){
	if(a.l!=b.l)return a.l>b.l;
	return a.s>b.s;
}
bool cmp2(node a,node b){
	return a.s+b.s>b.s+a.s;
}
vector<node>a;
node b[11][11][2];
bool h[11][11][2];

signed main(){
	int n=read(),k=read();
	bool f=0;
	for(int i=0;i<n;i++){
		a.pb();
		char ch=getchar();
		while(ch<'0'||ch>'9') ch=getchar();
		while(ch>='0'&&ch<='9'){
			a[i].s+=ch;
			ch=getchar();
		}
		a[i].l=a[i].s.size();
		a[i].z=0;
		while(a[i].z<a[i].l&&a[i].s[a[i].z]=='0') a[i].z++;
		a[i].id=i;
		if(a[i].s[0]!='0') f=1;
	}
	sort(a.begin(),a.end(),cmp1);
	if(f){
		vector<node>v;
		bool g=0;
		for(int i=0;i<k;i++){
			v.pb(a[i]);
			if(a[i].s[0]!='0')g=1;
		}
		if(!g){
			for(int i=k;i<n;i++){
				if(a[i].s[0]!='0'){
					v[k-1]=a[i];
					break;
				}
			}
		}
		sort(v.begin(),v.end(),cmp2);
		for(int i=0;i<k;i++) cout<<v[i].s;
		return 0;
	}
	for(int i=0;i<n;i++){
		if(a[i].z==a[i].l) continue;
		int x=(i<k),y=a[i].l,z=a[i].z;
		if(!h[y][z][x]||a[i].s>b[y][z][x].s){
			h[y][z][x]=1;
			b[y][z][x]=a[i];
		}
	}
	vector<node>p,q;
	long long s1=0,s2=0;
	for(int i=0;i<k;i++){
		p.pb(a[i]);
		s1+=a[i].l;
	}
	for(int i=0;i<k-1;i++){
		q.pb(a[i]);
		s2+=a[i].l;
	}
	sort(p.begin(),p.end(),cmp2);
	sort(q.begin(),q.end(),cmp2);
	string ans="";
	long long mx=-1;
	for(int l=1;l<=10;l++){
		for(int z=0;z<l;z++){
			for(int x=0;x<2;x++){
				if(!h[l][z][x]) continue;
				node t=b[l][z][x];
				string cur=t.s.substr(t.z);
				long long len;
				if(x){
					len=s1-z;
					for(int i=0;i<p.size();i++) if(p[i].id!=t.id) cur+=p[i].s;
				}
				else{
					len=s2+l-z;
					for(int i=0;i<q.size();i++) cur+=q[i].s;
				}
				if(len>mx||(len==mx&&cur>ans)){
					mx=len;
					ans=cur;
				}
			}
		}
	}
	if(ans=="") cout<<0;
	else cout<<ans;
	return 0;
}
```

::::

---

### 题解 6：题解：AT_abc471_f [ABC471F] Concat (maximize)

- 作者：wht_1218（UID 1065052）
- 发布时间：2026-08-16 11:14
- 点赞：3
- 原文链接：https://www.luogu.com.cn/article/wdatmus2

显然 dp 不太可做。（或者我不会）

考虑贪心。

首先如果输入没有前导 0 则是好做的，选出长度最长的 $k$ 个，长度相等时按对应数字大小大者优先，找出将要选的串后再按照字符串加法 $s+t>t+s$ 排序即可。

但是有前导 0，意味着长度最长的 $k$ 个串中里面可能是假的。而且这种假只针对最终答案中最开头的串。

然后赛时不会做了。

考虑用**没被选的最优串**替换**将要选的最劣串**（即替换开头）或不替换。两者情况取最优者。

显然没被选的最优串是没被选的串中对应数字最大的字符串，将要选的最劣串是最后一个选到的串。若前者对应数字大于后者，则替换。

::::success[感性理解为什么是对的。]
若前者对应数字大于后者，则在这个数为开头时替换后会使答案优。
::::

[提交记录](https://atcoder.jp/contests/abc471/submissions/78451997)

---

### 题解 7：题解：AT_abc471_f [ABC471F] Concat (maximize)

- 作者：_Alyx（UID 751367）
- 发布时间：2026-08-16 09:40
- 点赞：2
- 原文链接：https://www.luogu.com.cn/article/b21rh8p4

考虑贪心地去拼字符串，那自然可以想到如下策略：按字符串长度排序，再按照字典序排序（类似[拼数](https://www.luogu.com.cn/problem/P1012)），选前 $k$ 个。

但是长度长的字符串可能有很多前导 $0$，把它放在最前面不一定最优。所以可以在没被选的字符串中找一个转为数字后最大的字符串，把它作为开头。答案即为两种方案的最大值。

::::success[code]
```cpp
#include<bits/stdc++.h>
#define int long long
using namespace std;
const int N=5e5+10;
bool pd(string s){
	int res=0;
	for(int i=0;i<s.size();i++) res+=(s[i]-'0');
	return (res!=0);
}
int digt(string s){
	int pos=0;while(pos<(int)s.size()&&s[pos]=='0') pos++;
	int sum=0;for(int i=pos;i<s.size();i++) sum=sum*10+s[i]-'0';
	return sum;
}
string s[N];
signed main(){
	ios::sync_with_stdio(0);
	cin.tie(0),cout.tie(0);
	int n,k;cin>>n>>k;
	for(int i=1;i<=n;i++) cin>>s[i];
	sort(s+1,s+n+1,[&](string a,string b){
		if (a.size()!=b.size()) return a.size()>b.size();
		return a+b>b+a;
	});
	string maxn="";for(int i=k+1;i<=n;i++) if(digt(s[i])>digt(maxn)) maxn=s[i];
	sort(s+1,s+k+1,[&](string a,string b){return a+b>b+a;});
	string res="",res1="";
	for(int i=1;i<=k;i++) res+=s[i];
	s[k+1]=maxn;swap(s[1],s[k+1]);sort(s+2,s+k+2,[&](string a,string b){
		if (a.size()!=b.size()) return a.size()>b.size();
		return a+b>b+a;
	});
	for(int i=1;i<=k;i++) res1+=s[i];
	int pos=0;while(pos<(int)res.size()&&res[pos]=='0') pos++;
	int pos1=0;while(pos1<(int)res.size()&&res1[pos1]=='0') pos1++;
	string ans1=((pos==(int)res.size())?"0":res.substr(pos));
	string ans2=((pos1==(int)res1.size())?"0":res1.substr(pos1));
	if(ans1.size()!=ans2.size()) cout<<((ans1.size()>ans2.size())?ans1:ans2);
	else cout<<max(ans1,ans2);
	return 0;
}
```
::::

---

